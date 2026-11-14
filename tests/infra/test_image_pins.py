import re
import shlex
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DOCKERFILES = ["backend/Dockerfile", "frontend/Dockerfile"]
DIGEST = re.compile(r"@sha256:[0-9a-f]{64}$")


def _instructions(text: str) -> list[str]:
    instructions: list[str] = []
    pending = ""
    for line in text.splitlines():
        line = line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.endswith("\\"):
            pending += line[:-1]
        else:
            instructions.append(pending + line)
            pending = ""
    if pending:
        instructions.append(pending)
    return instructions


def _options(body: str) -> tuple[list[tuple[str, str]], str]:
    options: list[tuple[str, str]] = []
    pattern = r"""--([\w-]+)(?:=((?:[^\s"'\\]|\\.|"[^"]*"|'[^']*')+))?(?=\s|$)"""
    while match := re.match(pattern, body):
        value = shlex.split(match[2])[0] if match[2] else ""
        options.append((match[1].lower(), value))
        body = body[match.end() :].lstrip()
    return options, body


def _image_refs(text: str) -> list[str]:
    stages: set[str] = set()
    stage_index = -1
    refs: list[str] = []
    for instruction in _instructions(text):
        parts = instruction.split(maxsplit=1)
        if len(parts) != 2:
            continue
        command, body = parts[0].upper(), parts[1]
        options, body = _options(body)
        candidates: list[str] = []
        if command == "FROM":
            stage_index += 1
            fields = body.split()
            candidates.append(fields[0])
        elif command == "COPY":
            candidates.extend(value for name, value in options if name == "from")
        elif command == "RUN":
            for name, value in options:
                if name == "mount":
                    for field in value.split(","):
                        key, separator, ref = field.partition("=")
                        if key.lower() == "from" and separator:
                            candidates.append(ref)
        for ref in candidates:
            local_index = (
                command == "COPY"
                and re.fullmatch(r"[0-9]+", ref) is not None
                and int(ref) < stage_index
            )
            if ref.lower() not in stages | {"scratch"} and not local_index:
                refs.append(ref)
        if command == "FROM" and len(fields) == 3 and fields[1].upper() == "AS":
            stages.add(fields[2].lower())
    return refs


def _unpinned_refs(text: str) -> list[str]:
    return [ref for ref in _image_refs(text) if not DIGEST.search(ref)]


def test_dockerfile_images_pinned_by_digest() -> None:
    for name in DOCKERFILES:
        text = (ROOT / name).read_text()
        assert _image_refs(text), f"no image references found in {name}"
        unpinned = _unpinned_refs(text)
        assert not unpinned, f"{name}: not pinned by digest: {unpinned}"


def test_stage_reference_is_accepted() -> None:
    text = "FROM a:1@sha256:" + "0" * 64 + " AS build\nCOPY --from=build /x /y\n"
    assert len(_image_refs(text)) == 1
    assert _unpinned_refs(text) == []


def test_unpinned_image_is_reported() -> None:
    assert _unpinned_refs("FROM a:1\n") == ["a:1"]


@pytest.mark.parametrize(
    "ref", ["ghcr.io/astral-sh/uv:latest", "uv:latest", "uv", "123"]
)
def test_unpinned_run_mount_is_reported(ref: str) -> None:
    text = f"FROM scratch\nRUN --mount=type=bind,from={ref},target=/uv /uv --help\n"
    assert _unpinned_refs(text) == [ref]


def test_run_mounts_accept_pins_and_local_stages() -> None:
    pinned = "uv:1@sha256:" + "a" * 64
    text = (
        "FROM scratch AS Build\nFROM scratch AS runtime\n"
        "RUN --mount=from=bUiLd,target=/build "
        "--mount=from=scratch,target=/empty "
        f"--mount=from={pinned},target=/uv true\n"
    )
    assert _image_refs(text) == [pinned]
    assert _unpinned_refs(text) == []


def test_numeric_run_mount_is_external_even_when_stage_exists() -> None:
    pinned = "a:1@sha256:" + "0" * 64
    text = (
        f"FROM scratch AS source\nFROM {pinned}\n"
        "RUN --mount=type=bind,from=0,target=/probe true\n"
    )
    assert _unpinned_refs(text) == ["0"]


@pytest.mark.parametrize("key", ["from", "FROM", "FrOm"])
def test_mount_source_keys_are_case_insensitive(key: str) -> None:
    text = f"FROM scratch\nRUN --mount={key}=uv:latest,target=/uv true\n"
    assert _unpinned_refs(text) == ["uv:latest"]


def test_unindented_continuation_keeps_mount_source_and_later_mount() -> None:
    text = (
        "FROM scratch\nRUN --mount=type=bind,from=uv\\\n"
        ":latest,target=/uv --mount=from=other,target=/other true\n"
    )
    assert _unpinned_refs(text) == ["uv:latest", "other"]


def test_quoted_mount_value_keeps_source_and_later_mount() -> None:
    text = (
        'FROM scratch\nRUN --mount=type=bind,"source=/a b",from=uv:latest '
        "--mount=from=other,target=/other true\n"
    )
    assert _unpinned_refs(text) == ["uv:latest", "other"]


def test_multiline_mounts_and_comment_lines_are_scanned() -> None:
    text = (
        "FROM scratch\nRUN --network=none \\\n"
        "    --mount=from=uv:latest,target=/uv \\\n"
        "    # mount inputs\n"
        "    --mount=type=bind,from=other,target=/other \\\n"
        "    true\n"
    )
    assert _unpinned_refs(text) == ["uv:latest", "other"]


@pytest.mark.parametrize(
    "instruction",
    [
        "RUN echo --mount=from=uv:latest,target=/uv",
        "RUN printf '%s' '--mount=from=uv:latest,target=/uv'",
        "COPY file--from=uv:latest /target",
        "# RUN --mount=from=uv:latest,target=/uv true",
    ],
)
def test_shell_text_is_not_an_instruction_option(instruction: str) -> None:
    assert _image_refs("FROM scratch\n" + instruction) == []


def test_from_and_copy_references_keep_stage_and_pin_rules() -> None:
    pinned = "a:1@sha256:" + "0" * 64
    text = (
        f"FROM --platform=linux/amd64 {pinned} AS build\n"
        "FROM build AS runtime\nCOPY --from=build /a /b\n"
        "COPY --from=0 /a /b\nCOPY --from=scratch /a /b\n"
        "COPY --from=123 /a /b\nCOPY --from=external /a /b\n"
        "COPY --from=external:1 /a /b\n"
        f"COPY --from={pinned} /a /b\n"
    )
    assert _unpinned_refs(text) == ["123", "external", "external:1"]


def test_numeric_from_is_an_external_image() -> None:
    assert _unpinned_refs("FROM scratch\nFROM 0\n") == ["0"]

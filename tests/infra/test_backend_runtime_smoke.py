from __future__ import annotations

import http.client
import importlib.util
import os
import subprocess
from pathlib import Path
from types import ModuleType
from unittest.mock import MagicMock

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".github/scripts/backend-runtime-smoke.py"
IMAGE_ID = "sha256:" + "a" * 64


@pytest.fixture
def smoke() -> ModuleType:
    spec = importlib.util.spec_from_file_location("backend_runtime_smoke", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DockerStub:
    def __init__(self, smoke: ModuleType) -> None:
        self.smoke = smoke
        self.calls: list[list[str]] = []
        self.user = "1000:1000"
        self.running = True
        self.uv_present = False
        self.runtime_uid = 1000
        self.output = ""
        self.health_codes = [0]
        self.fail_at: str | None = None
        self.error: BaseException | None = None
        self.elapsed = 0.0

    def sleep(self, duration: float) -> None:
        assert 0 <= duration <= self.smoke.POLL_INTERVAL
        self.elapsed += duration

    def run(
        self,
        args: list[str],
        *,
        stdin: int,
        capture_output: bool,
        text: bool,
        check: bool,
        timeout: float,
    ) -> subprocess.CompletedProcess[str]:
        assert stdin == subprocess.DEVNULL
        assert capture_output and text and not check
        assert 0 < timeout <= self.smoke.COMMAND_TIMEOUT
        assert args[0] == "docker"
        self.calls.append(args)
        operation = args[1]
        stdout = self.output
        code = 0
        if operation == "image":
            assert args[2:] == ["inspect", "--format", "{{.Config.User}}", IMAGE_ID]
            stdout = self.user + "\n"
        elif operation == "inspect":
            assert args[2:4] == ["--format", "{{.State.Running}}"]
            stdout = "true\n" if self.running else "false\n"
        elif operation == "exec":
            assert args[3:5] == ["python", "-B"]
            if args[5:] == ["-c", self.smoke.RUNTIME_PROBE]:
                operation = "runtime"
                code = int(self.uv_present or self.runtime_uid == 0)
            elif args[5:] == ["-c", self.smoke.HEALTH_PROBE]:
                operation = "health"
                code = self.health_codes[0]
                if len(self.health_codes) > 1:
                    self.health_codes.pop(0)
            else:
                assert args[5] == "-m" and args[7:] == ["--help"]
                assert args[6] in self.smoke.MODULES
                operation = args[6]
        else:
            assert operation in {"create", "start", "rm"}
        if operation == self.fail_at:
            if self.error is not None:
                raise self.error
            code = 1
        return subprocess.CompletedProcess(
            args, code, stdout=stdout, stderr=self.output
        )


@pytest.fixture
def docker_stub(smoke: ModuleType, monkeypatch: pytest.MonkeyPatch) -> DockerStub:
    stub = DockerStub(smoke)
    monkeypatch.setattr(smoke.subprocess, "run", stub.run)
    monkeypatch.setattr(smoke.time, "monotonic", lambda: stub.elapsed)
    monkeypatch.setattr(smoke.time, "sleep", stub.sleep)
    monkeypatch.setattr(smoke, "STARTUP_TIMEOUT", 1.0)
    return stub


def assert_cleanup(stub: DockerStub) -> str:
    create = next(call for call in stub.calls if call[1] == "create")
    container = create[create.index("--name") + 1]
    assert stub.calls[-1] == ["docker", "rm", "--force", container]
    return container


def test_smoke_runs_exact_image_default_command_and_user(
    smoke: ModuleType, docker_stub: DockerStub, capsys: pytest.CaptureFixture[str]
) -> None:
    assert smoke.main([IMAGE_ID]) == 0
    assert "Backend runtime smoke passed" in capsys.readouterr().out
    container = assert_cleanup(docker_stub)
    assert docker_stub.calls[1] == [
        "docker",
        "create",
        "--pull=never",
        "--name",
        container,
        "--network",
        "none",
        "--read-only",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--tmpfs",
        "/tmp:rw,nosuid,nodev,noexec,size=64m",
        IMAGE_ID,
    ]
    assert docker_stub.calls[2] == ["docker", "start", container]
    assert docker_stub.calls[3] == [
        "docker",
        "inspect",
        "--format",
        "{{.State.Running}}",
        container,
    ]
    executions = [call for call in docker_stub.calls if call[1] == "exec"]
    assert executions == [
        ["docker", "exec", container, "python", "-B", "-c", smoke.HEALTH_PROBE],
        ["docker", "exec", container, "python", "-B", "-c", smoke.RUNTIME_PROBE],
        *[
            ["docker", "exec", container, "python", "-B", "-m", module, "--help"]
            for module in ("app.worker", "app.bootstrap_demo", "app.bootstrap_hosting")
        ],
    ]


@pytest.mark.parametrize(
    "image_id",
    ["", "backend:latest", "sha256:" + "a" * 63, "sha256:" + "A" * 64, IMAGE_ID + " x"],
)
def test_smoke_rejects_nonexact_image_ids(
    smoke: ModuleType, docker_stub: DockerStub, image_id: str
) -> None:
    assert smoke.main([image_id]) == 1
    assert docker_stub.calls == []


def test_smoke_accepts_only_one_image_id(
    smoke: ModuleType, docker_stub: DockerStub
) -> None:
    with pytest.raises(SystemExit) as error:
        smoke.main([IMAGE_ID, IMAGE_ID])
    assert error.value.code == 2
    assert docker_stub.calls == []


@pytest.mark.parametrize(
    "user",
    [
        "",
        "root",
        "root:1000",
        "0",
        "0:1000",
        "00:1000",
        "admin",
        "nonroot:1000",
        "-1:1000",
        "1000x",
        "\u0661\u0660\u0660\u0660",
    ],
)
def test_smoke_rejects_nonpositive_or_named_uid_before_startup(
    smoke: ModuleType,
    docker_stub: DockerStub,
    capsys: pytest.CaptureFixture[str],
    user: str,
) -> None:
    docker_stub.user = user
    assert smoke.main([IMAGE_ID]) == 1
    assert "positive numeric runtime UID" in capsys.readouterr().err
    assert [call[1] for call in docker_stub.calls] == ["image"]


@pytest.mark.parametrize("user", ["1", "1000", "01000:1000"])
def test_smoke_accepts_positive_numeric_configured_uid(
    smoke: ModuleType, docker_stub: DockerStub, user: str
) -> None:
    docker_stub.user = user
    assert smoke.main([IMAGE_ID]) == 0
    assert_cleanup(docker_stub)


@pytest.mark.parametrize("failure", ["uv", "root"])
def test_smoke_labels_independent_runtime_probe_failure(
    smoke: ModuleType,
    docker_stub: DockerStub,
    capsys: pytest.CaptureFixture[str],
    failure: str,
) -> None:
    docker_stub.uv_present = failure == "uv"
    docker_stub.runtime_uid = 0 if failure == "root" else 1000
    docker_stub.output = "untrusted image output"
    assert smoke.main([IMAGE_ID]) == 1
    captured = capsys.readouterr()
    assert "independent uv/nonroot probe failed (exit 1)" in captured.err
    assert "untrusted image output" not in captured.out + captured.err
    assert_cleanup(docker_stub)
    assert not any("--help" in call for call in docker_stub.calls)


def test_smoke_fails_and_cleans_up_when_default_command_exits(
    smoke: ModuleType, docker_stub: DockerStub, capsys: pytest.CaptureFixture[str]
) -> None:
    docker_stub.running = False
    assert smoke.main([IMAGE_ID]) == 1
    assert "default backend command exited" in capsys.readouterr().err
    assert_cleanup(docker_stub)
    assert not any(call[1] == "exec" for call in docker_stub.calls)


def test_smoke_fails_and_cleans_up_when_api_never_becomes_healthy(
    smoke: ModuleType, docker_stub: DockerStub, capsys: pytest.CaptureFixture[str]
) -> None:
    docker_stub.health_codes = [1]
    assert smoke.main([IMAGE_ID]) == 1
    assert "HTTP 200 and health JSON before timeout" in capsys.readouterr().err
    assert docker_stub.elapsed == smoke.STARTUP_TIMEOUT
    assert_cleanup(docker_stub)
    assert not any(smoke.RUNTIME_PROBE in call for call in docker_stub.calls)
    assert not any("--help" in call for call in docker_stub.calls)


def test_smoke_waits_for_api_startup(
    smoke: ModuleType, docker_stub: DockerStub
) -> None:
    docker_stub.health_codes = [1, 0]
    assert smoke.main([IMAGE_ID]) == 0
    assert docker_stub.elapsed == smoke.POLL_INTERVAL
    assert_cleanup(docker_stub)


@pytest.mark.parametrize(
    "operation",
    ["create", "start", "app.worker", "app.bootstrap_demo", "app.bootstrap_hosting"],
)
def test_smoke_propagates_command_failure_and_cleans_up(
    smoke: ModuleType, docker_stub: DockerStub, operation: str
) -> None:
    docker_stub.fail_at = operation
    assert smoke.main([IMAGE_ID]) == 1
    assert_cleanup(docker_stub)


@pytest.mark.parametrize(
    "operation", ["create", "start", "runtime", "health", "app.worker"]
)
def test_smoke_bounds_subprocess_waits_and_cleans_up(
    smoke: ModuleType, docker_stub: DockerStub, operation: str
) -> None:
    docker_stub.fail_at = operation
    docker_stub.error = subprocess.TimeoutExpired("docker", 15)
    assert smoke.main([IMAGE_ID]) == 1
    assert_cleanup(docker_stub)


def test_smoke_cleans_up_on_interruption(
    smoke: ModuleType, docker_stub: DockerStub
) -> None:
    docker_stub.fail_at = "start"
    docker_stub.error = KeyboardInterrupt()
    assert smoke.main([IMAGE_ID]) == 130
    assert_cleanup(docker_stub)


def test_smoke_reports_cleanup_failure(
    smoke: ModuleType, docker_stub: DockerStub
) -> None:
    docker_stub.fail_at = "rm"
    assert smoke.main([IMAGE_ID]) == 1


@pytest.mark.parametrize(
    ("uid", "euid", "filename", "known_path"),
    [
        (0, 1000, None, False),
        (1000, 0, None, False),
        (1000, 1000, "uv", False),
        (1000, 1000, "uvx", False),
        (1000, 1000, None, True),
        (1000, 1000, None, False),
    ],
)
def test_runtime_probe_checks_real_uid_and_uv_files(
    smoke: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    uid: int,
    euid: int,
    filename: str | None,
    known_path: bool,
) -> None:
    monkeypatch.setattr(os, "getuid", lambda: uid)
    monkeypatch.setattr(os, "geteuid", lambda: euid)
    monkeypatch.setattr(os, "get_exec_path", lambda: ["/custom/bin"])
    monkeypatch.setattr(
        Path,
        "is_file",
        lambda path: (
            (known_path and str(path) == "/uv")
            or (filename is not None and path == Path("/custom/bin") / filename)
        ),
    )
    if uid == 0 or euid == 0 or filename is not None or known_path:
        with pytest.raises(SystemExit):
            exec(smoke.RUNTIME_PROBE, {})
    else:
        exec(smoke.RUNTIME_PROBE, {})


@pytest.mark.parametrize("filename", ["uv", "uvx"])
def test_runtime_probe_rejects_nonexecutable_files_on_custom_path(
    smoke: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    filename: str,
) -> None:
    runtime_bin = tmp_path / "custom-runtime-bin"
    runtime_bin.mkdir()
    binary = runtime_bin / filename
    binary.write_bytes(b"")
    binary.chmod(0o644)
    assert binary.stat().st_mode & 0o777 == 0o644
    monkeypatch.setenv("PATH", str(runtime_bin))
    monkeypatch.setattr(os, "getuid", lambda: 1000)
    monkeypatch.setattr(os, "geteuid", lambda: 1000)
    is_file = Path.is_file
    monkeypatch.setattr(
        Path,
        "is_file",
        lambda path: path.is_relative_to(tmp_path) and is_file(path),
    )
    with pytest.raises(SystemExit, match="The runtime contains uv"):
        exec(smoke.RUNTIME_PROBE, {})


@pytest.mark.parametrize(
    "directory",
    [
        "/",
        "/bin",
        "/sbin",
        "/usr/bin",
        "/usr/sbin",
        "/usr/local/bin",
        "/usr/local/sbin",
    ],
)
@pytest.mark.parametrize("filename", ["uv", "uvx"])
def test_runtime_probe_rejects_nonexecutable_uv_at_known_paths(
    smoke: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    directory: str,
    filename: str,
) -> None:
    monkeypatch.setattr(os, "getuid", lambda: 1000)
    monkeypatch.setattr(os, "geteuid", lambda: 1000)
    monkeypatch.setenv("PATH", "/custom/runtime-bin")
    known_path = Path(directory) / filename
    monkeypatch.setattr(Path, "is_file", lambda path: path == known_path)
    with pytest.raises(SystemExit, match="The runtime contains uv"):
        exec(smoke.RUNTIME_PROBE, {})


@pytest.mark.parametrize(
    ("status", "body", "valid"),
    [
        (200, b'{"status":"ok"}', True),
        (503, b'{"status":"ok"}', False),
        (201, b'{"status":"ok"}', False),
        (302, b'{"status":"ok"}', False),
        (200, b'{"status":"failed"}', False),
        (200, b'{"status":"ok","extra":true}', False),
        (200, b"{}", False),
        (200, b"not json", False),
    ],
)
def test_health_probe_requires_http_200_and_exact_json(
    smoke: ModuleType,
    monkeypatch: pytest.MonkeyPatch,
    status: int,
    body: bytes,
    valid: bool,
) -> None:
    response = MagicMock()
    response.status = status
    response.read.return_value = body
    connection = MagicMock()
    connection.getresponse.return_value = response
    connect = MagicMock(return_value=connection)
    monkeypatch.setattr(http.client, "HTTPConnection", connect)
    if valid:
        exec(smoke.HEALTH_PROBE, {})
        response.read.assert_called_once_with(4096)
    else:
        with pytest.raises((SystemExit, ValueError)):
            exec(smoke.HEALTH_PROBE, {})
    connect.assert_called_once_with("127.0.0.1", 8000, timeout=2)
    connection.request.assert_called_once_with("GET", "/healthz")
    connection.close.assert_called_once_with()


def test_health_probe_rejects_unreachable_api(
    smoke: ModuleType, monkeypatch: pytest.MonkeyPatch
) -> None:
    connection = MagicMock()
    connection.request.side_effect = OSError("Connection refused")
    connect = MagicMock(return_value=connection)
    monkeypatch.setattr(http.client, "HTTPConnection", connect)
    with pytest.raises(OSError, match="Connection refused"):
        exec(smoke.HEALTH_PROBE, {})
    connection.close.assert_called_once_with()


def test_workflow_smokes_built_backend_after_evidence_even_if_policy_fails() -> None:
    workflow = yaml.safe_load((ROOT / ".github/workflows/images.yml").read_text())
    job = workflow["jobs"]["scan"]
    steps = job["steps"]
    smoke_steps = [
        step for step in steps if step["name"] == "Smoke the built backend runtime"
    ]
    assert len(smoke_steps) == 1
    step = smoke_steps[0]
    assert steps[-1] == step
    assert steps[-2]["name"] == "Upload image scan evidence"
    assert steps[-2]["if"] == "${{ always() && steps.scan.outcome == 'success' }}"
    assert steps.index(steps[-2]) > next(
        index
        for index, candidate in enumerate(steps)
        if candidate["name"] == "Enforce image scan policy and coverage"
    )
    build = next(candidate for candidate in steps if candidate.get("id") == "build")
    assert build["name"] == "Build and record the image ID"
    assert build["env"]["BUILD_TARGET"] == "${{ matrix.target }}"
    assert '--target "$BUILD_TARGET"' in build["run"]
    matrix = job["strategy"]["matrix"]["include"]
    backend = next(row for row in matrix if row["name"] == "backend-runtime")
    assert backend["dockerfile"] == "backend/Dockerfile"
    assert backend["context"] == "."
    assert backend["target"] == "runtime"
    assert step == {
        "name": "Smoke the built backend runtime",
        "if": (
            "${{ !cancelled() && matrix.name == 'backend-runtime' "
            "&& steps.build.outcome == 'success' }}"
        ),
        "env": {"IMAGE_ID": "${{ steps.build.outputs.image_id }}"},
        "run": (
            "set -euo pipefail\n"
            'python3 .github/scripts/backend-runtime-smoke.py "$IMAGE_ID"\n'
        ),
    }
    assert "continue-on-error" not in job
    assert all("continue-on-error" not in candidate for candidate in steps)

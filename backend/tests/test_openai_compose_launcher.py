"""Check the OpenAI Compose launcher with a local Docker stub."""

import json
import os
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import uuid
from collections.abc import Iterator
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, cast

import pytest

ROOT = Path(__file__).resolve().parents[2]
LAUNCHER = ROOT / "infra/openai/compose-up.sh"
COMPOSE = ROOT / "compose.yaml"
COMPOSE_KROGER = ROOT / "compose.kroger.yaml"
KROGER_FIXTURE = (
    "The Compose configuration does not set FEWIA_KROGER_MODE to fixture "
    "on api and worker."
)
KROGER_LIVE = (
    "The Compose configuration does not set FEWIA_KROGER_MODE to live "
    "on api and worker."
)
ERROR = "OpenAI Compose launch failed.\n"
KEY_VALUE = "sk-PRIVATE_KEY_SENTINEL"
KEY_MISSING = "Set FEWIA_OPENAI_API_KEY in .env."
SECRET = "The OpenAI key secret in compose.yaml is not valid."
CONFIG = (
    "Docker Compose could not read the configuration. Check that Docker is "
    "running and that .env is valid."
)
SECRET_PATH = "/run/secrets/openai_api_key"
URL_INVALID = (
    "FEWIA_OPENAI_MODELS_URL must start with http://127.0.0.1: and name that host."
)
SETUP_FAILED = "Setup did not finish. Run: docker compose logs bootstrap"
API_FAILED = "The API did not become healthy. Run: docker compose logs api"
SKIPPED = "Skipped the OpenAI key check."
CHECK_ENV = "Checking .env."
CHECK_KEY = "Checking the OpenAI key."
CHECK_CONFIG = "Checking the Compose configuration."
SETUP_STAGE = "Setting up the database and demo user."
API_STAGE = "Waiting for the API."
VISIBLE_STDERR = (
    "COMPOSE_PULL_STDERR\nCOMPOSE_BUILD_STDERR\nCOMPOSE_STOP_STDERR\n"
    "COMPOSE_UP_STDERR\nCOMPOSE_UP_STDERR\nCOMPOSE_UP_STDERR\n"
)
BOOTSTRAP_STDERR = VISIBLE_STDERR.removesuffix("COMPOSE_UP_STDERR\n")
FAKE_DOCKER = """\
import json
import os
from pathlib import Path
import sys

args = sys.argv[1:]
sub = args[args.index("--project-directory") + 2]
with Path(os.environ["FAKE_LOG"]).open("a") as log:
    log.write(json.dumps({
        "args": args,
        "cwd": os.getcwd(),
        "project": os.environ.get("COMPOSE_PROJECT_NAME"),
        "profiles": os.environ.get("COMPOSE_PROFILES"),
    }) + "\\n")
if sub == "config":
    print("PRIVATE_ERROR_SENTINEL", file=sys.stderr)
    print(os.environ["FAKE_CONFIG"])
    sys.exit(int(os.environ["FAKE_CONFIG_STATUS"]))
if sub == "exec":
    print("PRIVATE_ROTATION_SENTINEL")
    print("PRIVATE_ROTATION_SENTINEL", file=sys.stderr)
    password_input = sys.stdin.read()
    expected = (Path.cwd() / ".fewia-state/database-admin-password").read_text()
    assert expected not in repr(args)
    assert password_input == (
        "SET password_encryption = 'scram-sha-256';\\n"
        "\\\\password fewia\\n"
        f"{expected}\\n{expected}\\n"
    )
    sys.exit(int(os.environ.get("FAKE_ROTATION_STATUS", "0")))
if sub == "ps":
    print("PRIVATE_ERROR_SENTINEL", file=sys.stderr)
    if args[-1] == "bootstrap":
        state = os.environ.get("FAKE_BOOTSTRAP", "exited:0")
        if state == "none":
            sys.exit(0)
        entry = {"Service": "bootstrap", "State": state.split(":")[0]}
        if ":" in state:
            entry["ExitCode"] = int(state.split(":")[1])
    else:
        entry = {
            "Service": "api",
            "State": "running",
            "Health": os.environ.get(
                "FAKE_DATABASE_HEALTH" if args[-1] == "postgres" else "FAKE_API_HEALTH",
                "healthy",
            ),
        }
        if args[-1] == "api" and "FAKE_API_HEALTH_SEQUENCE" in os.environ:
            states = json.loads(os.environ["FAKE_API_HEALTH_SEQUENCE"])
            calls = [
                json.loads(line)["args"]
                for line in Path(os.environ["FAKE_LOG"]).read_text().splitlines()
            ]
            count = sum(
                call[-4:] == ["ps", "--format", "json", "api"] for call in calls
            )
            entry["Health"] = states[min(count - 1, len(states) - 1)]
    if os.environ.get("FAKE_PS_STYLE", "array") == "array":
        print(json.dumps([entry]))
    else:
        print(json.dumps(entry))
    sys.exit(0)
name = sub.upper()
print(f"COMPOSE_{name}_STDOUT")
print(f"COMPOSE_{name}_STDERR", file=sys.stderr)
sys.exit(int(os.environ.get(f"FAKE_{name}_STATUS", "0")))
"""
FAKE_CLOCK_PYTHON = """\
import builtins
import json
import os
from pathlib import Path
import sys
import time

now = 0.0
clock_calls = 0
limit = float(os.environ["FEWIA_API_TIMEOUT_SECONDS"])
log = Path(os.environ["FAKE_CLOCK_LOG"])


def monotonic() -> float:
    global clock_calls
    clock_calls += 1
    if clock_calls > 100:
        raise SystemExit("Polling exceeded the simulated clock call limit.")
    return now


def sleep(seconds: float) -> None:
    global now
    if seconds <= 0 or now + seconds > limit + 1e-9:
        raise SystemExit("Polling exceeded the simulated deadline.")
    with log.open("a") as stream:
        stream.write(json.dumps({"at": now, "seconds": seconds}) + "\\n")
    now += seconds


class LauncherTime:
    __slots__ = ()
    monotonic = staticmethod(monotonic)
    sleep = staticmethod(sleep)

    def __getattr__(self, name: str) -> object:
        return getattr(time, name)


launcher_time = LauncherTime()


def launcher_import(
    name: str,
    globals: dict[str, object] | None = None,
    locals: dict[str, object] | None = None,
    fromlist: tuple[str, ...] = (),
    level: int = 0,
) -> object:
    if name == "time" and level == 0:
        return launcher_time
    return builtins.__import__(name, globals, locals, fromlist, level)


launcher_builtins = vars(builtins).copy()
launcher_builtins["__import__"] = launcher_import
sys.argv = sys.argv[1:]
exec(
    compile(sys.stdin.read(), "compose-up.sh", "exec"),
    {"__name__": "__main__", "__builtins__": launcher_builtins},
)
"""


def _stages(key_line: str = SKIPPED, port: str = "5173") -> list[str]:
    return [
        CHECK_ENV,
        CHECK_KEY,
        key_line,
        "Preparing private local state.",
        CHECK_CONFIG,
        "Downloading images.",
        "COMPOSE_PULL_STDOUT",
        "Building images. The first run takes several minutes.",
        "COMPOSE_BUILD_STDOUT",
        "Stopping application services.",
        "COMPOSE_STOP_STDOUT",
        "Starting the internal database.",
        "COMPOSE_UP_STDOUT",
        "Rotating the internal database credential.",
        SETUP_STAGE,
        "COMPOSE_UP_STDOUT",
        "Starting services.",
        "COMPOSE_UP_STDOUT",
        "OpenAI Compose services started.",
        API_STAGE,
        f"FEWIA is ready at http://127.0.0.1:{port}/prototype",
    ]


def _text(lines: list[str]) -> str:
    return "".join(f"{line}\n" for line in lines)


@dataclass
class Launcher:
    root: Path
    outside: Path
    log: Path
    environment: dict[str, str]

    def run(
        self,
        config: object,
        *,
        from_root: bool = False,
        arguments: tuple[str, ...] = (),
        config_status: int = 0,
        up_status: int = 0,
        raw_config: str | None = None,
        extra: dict[str, str] | None = None,
        timeout: float | None = None,
    ) -> subprocess.CompletedProcess[str]:
        environment = {
            **self.environment,
            "FAKE_CONFIG": json.dumps(config) if raw_config is None else raw_config,
            "FAKE_CONFIG_STATUS": str(config_status),
            "FAKE_UP_STATUS": str(up_status),
            **(extra or {}),
        }
        script = self.root / "infra/openai/compose-up.sh"
        return subprocess.run(
            [
                "bash",
                "infra/openai/compose-up.sh" if from_root else str(script),
                *arguments,
            ],
            cwd=self.root if from_root else self.outside,
            env=environment,
            capture_output=True,
            text=True,
            check=False,
            timeout=timeout,
        )

    def calls(self) -> list[dict[str, Any]]:
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def write_env(self, *lines: str) -> None:
        (self.root / ".env").write_text("".join(f"{line}\n" for line in lines))


@pytest.fixture
def launcher(tmp_path: Path) -> Launcher:
    if os.getuid() == 0:
        pytest.skip("The launcher requires a nonroot host user.")
    root = tmp_path / "extracted source"
    scripts = root / "infra/openai"
    scripts.mkdir(parents=True)
    (scripts / "compose-up.sh").write_text(LAUNCHER.read_text())
    app = root / "backend/app"
    app.mkdir(parents=True)
    (app / "local_secret_state.py").write_text(
        (ROOT / "backend/app/local_secret_state.py").read_text()
    )
    (root / "compose.yaml").write_text("services: {}\n")
    (root / "compose.kroger.yaml").write_text("services: {}\n")
    (root / ".env").write_text(
        f"touch SHELL_EVALUATION_MARKER\nFEWIA_OPENAI_API_KEY={KEY_VALUE}\n"
    )
    (root / ".env").chmod(0o600)
    outside = tmp_path / "outside"
    outside.mkdir()
    binaries = tmp_path / "bin"
    binaries.mkdir()
    docker = binaries / "docker"
    docker.write_text(f"#!{sys.executable}\n{FAKE_DOCKER}")
    docker.chmod(0o755)
    log = tmp_path / "docker-calls.jsonl"
    environment = {
        name: value
        for name, value in os.environ.items()
        if not name.startswith(("COMPOSE_", "FEWIA_", "FAKE_"))
        and name != "WEB_HOST_PORT"
    }
    # Tests never reach OpenAI: the key check is skipped unless a test turns it on
    # and points it at a local server.
    environment.update(
        PATH=f"{binaries}{os.pathsep}{os.environ['PATH']}",
        FAKE_LOG=str(log),
        COMPOSE_PROJECT_NAME="launcher-test",
        COMPOSE_PROFILES="sample",
        COMPOSE_FILE="unrelated.yaml",
        FEWIA_SKIP_KEY_CHECK="1",
        FEWIA_SETUP_TIMEOUT_SECONDS="1",
        FEWIA_API_TIMEOUT_SECONDS="0.2",
        FEWIA_DATABASE_TIMEOUT_SECONDS="0",
    )
    return Launcher(root, outside, log, environment)


@pytest.fixture
def api_poll_clock(launcher: Launcher) -> Path:
    wrapper = launcher.root.parent / "bin/python3"
    wrapper.write_text(f"#!{sys.executable}\n{FAKE_CLOCK_PYTHON}")
    wrapper.chmod(0o755)
    log = launcher.root.parent / "clock-sleeps.jsonl"
    launcher.environment["FAKE_CLOCK_LOG"] = str(log)
    return log


class _ModelsHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        server = cast("_ModelsServer", self.server)
        server.requests.append((self.path, self.headers.get("Authorization")))
        self.send_response(server.status)
        if 300 <= server.status < 400:
            self.send_header("Location", "/v1/redirected")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, format: str, *args: object) -> None:
        return None


class _ModelsServer(ThreadingHTTPServer):
    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _ModelsHandler)
        self.status = 200
        self.requests: list[tuple[str, str | None]] = []

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}/v1/models"


@pytest.fixture
def models_server() -> Iterator[_ModelsServer]:
    server = _ModelsServer()
    thread = threading.Thread(
        target=server.serve_forever,
        kwargs={"poll_interval": 0.01},
        daemon=True,
    )
    thread.start()
    yield server
    server.shutdown()
    server.server_close()


def _key_check(url: str) -> dict[str, str]:
    return {"FEWIA_SKIP_KEY_CHECK": "0", "FEWIA_OPENAI_MODELS_URL": url}


def _config(
    *,
    secret_environment: str = "FEWIA_OPENAI_API_KEY",
    worker_secrets: list[object] | None = None,
    api_secrets: list[object] | None = None,
    api_path: str = SECRET_PATH,
    worker_path: str = SECRET_PATH,
    api_mode: str | None = "fixture",
    worker_mode: str | None = "fixture",
) -> dict[str, object]:
    api_environment = {"FEWIA_OPENAI_API_KEY_FILE": api_path}
    worker_environment = {"FEWIA_OPENAI_API_KEY_FILE": worker_path}
    if api_mode is not None:
        api_environment["FEWIA_KROGER_MODE"] = api_mode
    if worker_mode is not None:
        worker_environment["FEWIA_KROGER_MODE"] = worker_mode
    api: dict[str, object] = {"environment": api_environment}
    if api_secrets is not None:
        api["secrets"] = api_secrets
    if worker_secrets is None:
        worker_secrets = [{"source": "openai_api_key", "target": "openai_api_key"}]
    return {
        "secrets": {"openai_api_key": {"environment": secret_environment}},
        "services": {
            "api": api,
            "worker": {
                "environment": worker_environment,
                "secrets": worker_secrets,
            },
        },
        "private": "PRIVATE_CONFIG_SENTINEL",
    }


def _assert_no_leak(
    launcher: Launcher, result: subprocess.CompletedProcess[str]
) -> None:
    for output in (result.stdout, result.stderr):
        assert "PRIVATE_" not in output
        assert KEY_VALUE not in output
    if launcher.log.exists():
        assert KEY_VALUE not in launcher.log.read_text()


def _assert_rejected(
    launcher: Launcher,
    result: subprocess.CompletedProcess[str],
    detail: str = SECRET,
) -> None:
    assert result.returncode != 0
    assert result.stdout == _text(_stages()[:5])
    assert result.stderr == f"{ERROR}{detail}\n"
    _assert_no_leak(launcher, result)
    calls = launcher.calls()
    assert len(calls) == 1
    assert "config" in calls[0]["args"]


def _assert_key_missing(
    launcher: Launcher, result: subprocess.CompletedProcess[str]
) -> None:
    assert result.returncode != 0
    assert result.stdout == f"{CHECK_ENV}\n"
    assert result.stderr == f"{ERROR}{KEY_MISSING}\n"
    _assert_no_leak(launcher, result)
    assert not launcher.log.exists()


def _compose_prefix(launcher: Launcher, files: tuple[str, ...]) -> list[str]:
    return [
        "compose",
        "--env-file",
        ".env",
        "--env-file",
        ".env0600",
        *[part for name in files for part in ("-f", name)],
        "--project-directory",
        str(launcher.root),
    ]


@pytest.mark.parametrize("from_root", [True, False])
@pytest.mark.parametrize("arguments", [(), ("--build", "api")])
@pytest.mark.parametrize("live", [False, True])
def test_valid_config_starts_with_the_validated_inputs(
    launcher: Launcher, from_root: bool, arguments: tuple[str, ...], live: bool
) -> None:
    mode = "live" if live else "fixture"
    files = ("compose.yaml", "compose.kroger.yaml") if live else ("compose.yaml",)
    result = launcher.run(
        _config(api_mode=mode, worker_mode=mode),
        from_root=from_root,
        arguments=(("--kroger-live",) if live else ()) + arguments,
    )
    assert result.returncode == 0
    assert result.stdout == _text(_stages())
    assert result.stderr == VISIBLE_STDERR
    common = _compose_prefix(launcher, files)
    calls = launcher.calls()
    assert [call["args"] for call in calls] == [
        [*common, "config", "--no-path-resolution", "--format", "json"],
        [*common, "pull", "--ignore-buildable"],
        [*common, "build"],
        [*common, "stop", "api", "worker", "sync-worker", "bootstrap"],
        [*common, "up", "-d", "--no-deps", "postgres"],
        [*common, "ps", "--format", "json", "postgres"],
        [
            *common,
            "exec",
            "-T",
            "--user",
            "postgres",
            "postgres",
            "psql",
            "-X",
            "--no-password",
            "--host",
            "/var/run/postgresql",
            "--username",
            "fewia",
            "--dbname",
            "fewia",
            "--set",
            "ON_ERROR_STOP=1",
        ],
        [*common, "up", "-d", "--force-recreate", "bootstrap"],
        [*common, "ps", "-a", "--format", "json", "bootstrap"],
        [*common, "up", "-d", *arguments],
        [*common, "ps", "-a", "--format", "json", "bootstrap"],
        [*common, "ps", "--format", "json", "api"],
    ]
    for call in calls:
        assert call["cwd"] == str(launcher.root)
        assert call["project"] == "launcher-test"
        assert call["profiles"] == "sample"
    _assert_no_leak(launcher, result)
    assert not (launcher.root / "SHELL_EVALUATION_MARKER").exists()
    assert not (launcher.outside / "SHELL_EVALUATION_MARKER").exists()


def test_stage_lines_keep_their_order_around_compose_output(
    launcher: Launcher,
) -> None:
    result = launcher.run(_config())
    stages = [
        line for line in result.stdout.splitlines() if not line.startswith("COMPOSE_")
    ]
    assert stages == [line for line in _stages() if not line.startswith("COMPOSE_")]


def test_ndjson_ps_output_is_understood(launcher: Launcher) -> None:
    result = launcher.run(_config(), extra={"FAKE_PS_STYLE": "lines"})
    assert result.returncode == 0
    assert result.stdout == _text(_stages())


def test_ready_line_uses_web_host_port_from_the_environment(
    launcher: Launcher,
) -> None:
    launcher.write_env(f"FEWIA_OPENAI_API_KEY={KEY_VALUE}", "WEB_HOST_PORT=9090")
    result = launcher.run(_config(), extra={"WEB_HOST_PORT": "8081"})
    ready = "FEWIA is ready at http://127.0.0.1:8081/prototype\n"
    assert result.stdout.endswith(ready)


@pytest.mark.parametrize(
    ("line", "port"),
    [
        ("WEB_HOST_PORT=9090", "9090"),
        ('WEB_HOST_PORT="9091" # comment', "9091"),
        ("WEB_HOST_PORT=", "5173"),
        ("WEB_HOST_PORT=not-a-port", "5173"),
    ],
)
def test_ready_line_uses_web_host_port_from_env_file(
    launcher: Launcher, line: str, port: str
) -> None:
    launcher.write_env(f"FEWIA_OPENAI_API_KEY={KEY_VALUE}", line)
    result = launcher.run(_config())
    assert result.returncode == 0
    ready = f"FEWIA is ready at http://127.0.0.1:{port}/prototype\n"
    assert result.stdout.endswith(ready)


@pytest.mark.parametrize(
    "lines",
    [
        [],
        ["OTHER=1"],
        ["FEWIA_OPENAI_API_KEY="],
        ["FEWIA_OPENAI_API_KEY=   "],
        ['FEWIA_OPENAI_API_KEY=""'],
        ["FEWIA_OPENAI_API_KEY='  '"],
        [f"# FEWIA_OPENAI_API_KEY={KEY_VALUE}"],
        ["FEWIA_OPENAI_API_KEY= # comment only"],
        [f"FEWIA_OPENAI_API_KEY={KEY_VALUE}", "FEWIA_OPENAI_API_KEY="],
    ],
)
def test_missing_or_blank_key_fails_before_docker(
    launcher: Launcher, lines: list[str]
) -> None:
    launcher.write_env("touch SHELL_EVALUATION_MARKER", *lines)
    _assert_key_missing(launcher, launcher.run(_config()))
    assert not (launcher.root / "SHELL_EVALUATION_MARKER").exists()


@pytest.mark.parametrize(
    "line",
    [
        f"export FEWIA_OPENAI_API_KEY={KEY_VALUE}",
        f"FEWIA_OPENAI_API_KEY = {KEY_VALUE}",
        f'FEWIA_OPENAI_API_KEY="{KEY_VALUE}"',
        f"FEWIA_OPENAI_API_KEY='{KEY_VALUE}'",
        f"export FEWIA_OPENAI_API_KEY = '{KEY_VALUE}' # comment",
        f"FEWIA_OPENAI_API_KEY={KEY_VALUE} # comment",
    ],
)
def test_accepted_env_file_key_forms_start(launcher: Launcher, line: str) -> None:
    launcher.write_env("touch SHELL_EVALUATION_MARKER", line)
    result = launcher.run(_config())
    assert result.returncode == 0
    assert result.stdout == _text(_stages())
    assert result.stderr == VISIBLE_STDERR
    assert len(launcher.calls()) == 12
    assert not (launcher.root / "SHELL_EVALUATION_MARKER").exists()


def test_last_matching_line_wins(launcher: Launcher) -> None:
    launcher.write_env("FEWIA_OPENAI_API_KEY=", f"FEWIA_OPENAI_API_KEY={KEY_VALUE}")
    assert launcher.run(_config()).returncode == 0


def test_key_only_in_process_environment_starts(launcher: Launcher) -> None:
    launcher.write_env("OTHER=1")
    launcher.environment["FEWIA_OPENAI_API_KEY"] = KEY_VALUE
    result = launcher.run(_config())
    assert result.returncode == 0
    assert result.stderr == VISIBLE_STDERR
    assert len(launcher.calls()) == 12


@pytest.mark.parametrize(
    "config",
    [
        _config(secret_environment="OTHER_KEY"),
        _config(worker_secrets=[]),
        _config(worker_secrets=[{"source": "other", "target": "openai_api_key"}]),
        _config(worker_secrets=[{"source": "openai_api_key", "target": "other"}]),
        _config(
            worker_secrets=[
                {"source": "openai_api_key", "target": "openai_api_key"},
                {"source": "openai_api_key", "target": SECRET_PATH},
            ]
        ),
        _config(api_secrets=[{"source": "openai_api_key", "target": "openai_api_key"}]),
        _config(api_secrets=["openai_api_key"]),
        _config(api_path="/run/fewia/openai-api-key"),
        _config(worker_path="/run/fewia/openai-api-key"),
        _config(api_path=""),
    ],
)
def test_invalid_secret_shapes_fail_before_up(
    launcher: Launcher, config: dict[str, object]
) -> None:
    _assert_rejected(launcher, launcher.run(config))


@pytest.mark.parametrize(
    "config",
    [
        _config(api_mode=None),
        _config(worker_mode=None),
        _config(api_mode="live"),
        _config(worker_mode="live"),
        _config(api_mode="", worker_mode=""),
    ],
)
def test_missing_or_wrong_kroger_mode_fails_before_up(
    launcher: Launcher, config: dict[str, object]
) -> None:
    _assert_rejected(launcher, launcher.run(config), KROGER_FIXTURE)


@pytest.mark.parametrize(
    "config",
    [
        _config(api_mode=None, worker_mode="live"),
        _config(api_mode="live", worker_mode=None),
        _config(api_mode="fixture", worker_mode="live"),
        _config(api_mode="live", worker_mode="fixture"),
        _config(api_mode="fixture", worker_mode="fixture"),
        _config(api_mode="", worker_mode=""),
    ],
)
def test_missing_or_wrong_kroger_mode_fails_in_live_launch(
    launcher: Launcher, config: dict[str, object]
) -> None:
    result = launcher.run(config, arguments=("--kroger-live",))
    _assert_rejected(launcher, result, KROGER_LIVE)


def test_live_mode_config_is_rejected_by_default_launch(launcher: Launcher) -> None:
    config = _config(api_mode="live", worker_mode="live")
    _assert_rejected(launcher, launcher.run(config), KROGER_FIXTURE)


def test_kroger_live_flag_only_counts_as_the_first_argument(
    launcher: Launcher,
) -> None:
    result = launcher.run(_config(), arguments=("--build", "--kroger-live"))
    assert result.returncode == 0
    up = launcher.calls()[9]["args"]
    assert "compose.kroger.yaml" not in up
    assert up[-3:] == ["-d", "--build", "--kroger-live"]


def test_real_kroger_overlay_switches_api_and_worker_to_live() -> None:
    yaml = pytest.importorskip("yaml")
    compose = yaml.safe_load(COMPOSE_KROGER.read_text())
    for name in ("api", "worker"):
        environment = compose["services"][name]["environment"]
        assert environment["FEWIA_KROGER_MODE"] == "live"
        assert "FEWIA_KROGER_CLIENT_ID_FILE" in environment


def test_full_secret_target_path_is_accepted(launcher: Launcher) -> None:
    config = _config(
        worker_secrets=[{"source": "openai_api_key", "target": SECRET_PATH}]
    )
    assert launcher.run(config).returncode == 0


@pytest.mark.parametrize(
    "config",
    [None, [], {}, {"services": {}}, {"secrets": {}, "services": {}}],
)
def test_malformed_config_fails_closed(launcher: Launcher, config: object) -> None:
    _assert_rejected(launcher, launcher.run(config))


def test_invalid_json_fails_closed(launcher: Launcher) -> None:
    _assert_rejected(launcher, launcher.run(None, raw_config="PRIVATE_CONFIG_SENTINEL"))


def test_config_failure_does_not_start_services(launcher: Launcher) -> None:
    result = launcher.run(_config(), config_status=1)
    _assert_rejected(launcher, result, CONFIG)


@pytest.mark.parametrize("status", [1, 17])
def test_up_failure_reports_the_exit_code(launcher: Launcher, status: int) -> None:
    result = launcher.run(_config(), up_status=status)
    assert result.returncode != 0
    assert result.stdout == _text(_stages()[:13])
    assert result.stderr == (
        "COMPOSE_PULL_STDERR\nCOMPOSE_BUILD_STDERR\nCOMPOSE_STOP_STDERR\n"
        f"COMPOSE_UP_STDERR\n{ERROR}Docker Compose up failed with exit code {status}. "
        "Run the same command without the launcher to see the Compose output.\n"
    )
    _assert_no_leak(launcher, result)
    assert len(launcher.calls()) == 5


@pytest.mark.parametrize(("name", "calls"), [("PULL", 2), ("BUILD", 3)])
def test_pull_or_build_failure_stops_before_up(
    launcher: Launcher, name: str, calls: int
) -> None:
    result = launcher.run(_config(), extra={f"FAKE_{name}_STATUS": "9"})
    assert result.returncode == 1
    assert result.stderr.endswith(
        f"{ERROR}Docker Compose {name.lower()} failed with exit code 9. "
        "See the output above.\n"
    )
    assert "Starting services." not in result.stdout
    assert len(launcher.calls()) == calls
    _assert_no_leak(launcher, result)


def test_failed_setup_stops_before_the_api_wait(launcher: Launcher) -> None:
    result = launcher.run(_config(), extra={"FAKE_BOOTSTRAP": "exited:3"})
    assert result.returncode == 1
    assert result.stdout == _text(_stages()[:16])
    assert result.stderr == f"{BOOTSTRAP_STDERR}{ERROR}{SETUP_FAILED}\n"
    assert API_STAGE not in result.stdout
    assert len(launcher.calls()) == 9
    _assert_no_leak(launcher, result)


@pytest.mark.parametrize("state", ["running", "created", "none"])
def test_setup_timeout_stops_the_launch(launcher: Launcher, state: str) -> None:
    result = launcher.run(_config(), extra={"FAKE_BOOTSTRAP": state})
    assert result.returncode == 1
    assert result.stdout == _text(_stages()[:16])
    assert result.stderr == f"{BOOTSTRAP_STDERR}{ERROR}{SETUP_FAILED}\n"
    polls = [call for call in launcher.calls() if "ps" in call["args"]]
    assert len(polls) >= 2
    _assert_no_leak(launcher, result)


def test_api_poll_clock_keeps_stdlib_time_real(
    launcher: Launcher, api_poll_clock: Path
) -> None:
    wrapper = launcher.root.parent / "bin/python3"
    result = subprocess.run(
        [str(wrapper), "-"],
        input="""\
import importlib
import time

real_time = importlib.import_module("time")
assert time.sleep is not real_time.sleep
assert time.monotonic is not real_time.monotonic
assert time.monotonic() == 0.0
real_time.sleep(0)
real_time.monotonic()
assert time.monotonic() == 0.0
time.sleep(0.1)
assert time.monotonic() == 0.1
""",
        env=launcher.environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == ""
    assert result.stderr == ""
    sleeps = [json.loads(line) for line in api_poll_clock.read_text().splitlines()]
    assert sleeps == [{"at": 0.0, "seconds": 0.1}]


def test_api_starting_then_healthy_becomes_ready(
    launcher: Launcher, api_poll_clock: Path
) -> None:
    result = launcher.run(
        _config(),
        extra={"FAKE_API_HEALTH_SEQUENCE": json.dumps(["starting", "healthy"])},
        timeout=30,
    )
    assert result.returncode == 0
    assert result.stdout == _text(_stages())
    assert result.stderr == VISIBLE_STDERR
    common = _compose_prefix(launcher, ("compose.yaml",))
    calls = [call["args"] for call in launcher.calls()]
    api_probes = [
        index
        for index, call in enumerate(calls)
        if call == [*common, "ps", "--format", "json", "api"]
    ]
    assert len(api_probes) == 2
    assert calls.index([*common, "up", "-d"]) < api_probes[0] < api_probes[1]
    sleeps = [json.loads(line) for line in api_poll_clock.read_text().splitlines()]
    assert sleeps == [{"at": 0.0, "seconds": 0.2}]
    _assert_no_leak(launcher, result)


@pytest.mark.parametrize("health", ["starting", "unhealthy"])
@pytest.mark.parametrize("deadline", ["0.2", "5"])
def test_api_health_timeout_stops_the_launch(
    launcher: Launcher, api_poll_clock: Path, health: str, deadline: str
) -> None:
    result = launcher.run(
        _config(),
        extra={"FAKE_API_HEALTH": health, "FEWIA_API_TIMEOUT_SECONDS": deadline},
        timeout=30,
    )
    assert result.returncode == 1
    assert result.stdout == _text(_stages()[:20])
    assert result.stderr == f"{VISIBLE_STDERR}{ERROR}{API_FAILED}\n"
    assert "FEWIA is ready" not in result.stdout
    common = _compose_prefix(launcher, ("compose.yaml",))
    calls = [call["args"] for call in launcher.calls()]
    api_probes = [
        index
        for index, call in enumerate(calls)
        if call == [*common, "ps", "--format", "json", "api"]
    ]
    sleeps = [json.loads(line) for line in api_poll_clock.read_text().splitlines()]
    assert len(api_probes) == len(sleeps) + 1 >= 2
    if deadline == "5":
        assert len(api_probes) >= 3
    assert calls.index([*common, "up", "-d"]) < api_probes[0]
    elapsed = 0.0
    for sleep in sleeps:
        assert sleep["at"] == pytest.approx(elapsed)
        assert sleep["seconds"] > 0
        elapsed += sleep["seconds"]
    assert elapsed == pytest.approx(float(deadline))
    _assert_no_leak(launcher, result)


def _restricted_path(launcher: Launcher, *names: str) -> None:
    tools = launcher.root.parent / "limited-bin"
    tools.mkdir()
    for name in names:
        found = shutil.which(name)
        assert found is not None
        (tools / name).symlink_to(found)
    launcher.environment["PATH"] = str(tools)


def _run_bare(launcher: Launcher) -> subprocess.CompletedProcess[str]:
    bash = shutil.which("bash")
    assert bash is not None
    return subprocess.run(
        [bash, str(launcher.root / "infra/openai/compose-up.sh")],
        cwd=launcher.outside,
        env=launcher.environment,
        capture_output=True,
        text=True,
        check=False,
    )


def test_missing_python_names_the_step(launcher: Launcher) -> None:
    _restricted_path(launcher, "dirname")
    result = _run_bare(launcher)
    assert result.returncode != 0
    assert result.stdout == ""
    assert result.stderr == (
        f"{ERROR}Install Python 3; the launcher validates the configuration with it.\n"
    )


def test_missing_env_file_fails_before_docker(launcher: Launcher) -> None:
    (launcher.root / ".env").unlink()
    result = launcher.run(_config())
    assert result.returncode != 0
    assert result.stdout == f"{CHECK_ENV}\n"
    assert result.stderr == (
        f"{ERROR}Create .env from .env.example and set FEWIA_OPENAI_API_KEY.\n"
    )
    assert not launcher.log.exists()


def test_missing_docker_names_the_step(launcher: Launcher) -> None:
    _restricted_path(launcher, "dirname", "python3")
    result = _run_bare(launcher)
    assert result.returncode != 0
    assert result.stdout == f"{CHECK_ENV}\n"
    assert result.stderr == f"{ERROR}Install Docker Desktop with Docker Compose.\n"


@pytest.mark.parametrize("from_environment", [True, False])
def test_accepted_key_is_sent_as_a_bearer_token(
    launcher: Launcher, models_server: _ModelsServer, from_environment: bool
) -> None:
    if from_environment:
        launcher.write_env("OTHER=1")
        launcher.environment["FEWIA_OPENAI_API_KEY"] = KEY_VALUE
    else:
        launcher.write_env(f'FEWIA_OPENAI_API_KEY="{KEY_VALUE}" # comment')
    result = launcher.run(_config(), extra=_key_check(models_server.url))
    assert result.returncode == 0
    assert result.stdout == _text(_stages("OpenAI key accepted."))
    assert models_server.requests == [("/v1/models", f"Bearer {KEY_VALUE}")]
    _assert_no_leak(launcher, result)


@pytest.mark.parametrize("status", [401, 403])
def test_rejected_key_stops_before_any_docker_command(
    launcher: Launcher, models_server: _ModelsServer, status: int
) -> None:
    models_server.status = status
    result = launcher.run(_config(), extra=_key_check(models_server.url))
    assert result.returncode == 1
    assert result.stdout == _text([CHECK_ENV, CHECK_KEY])
    assert result.stderr == (
        f"{ERROR}OpenAI rejected FEWIA_OPENAI_API_KEY (HTTP {status}). "
        "Create a new key at https://platform.openai.com/api-keys and update .env.\n"
    )
    assert not launcher.log.exists()
    assert len(models_server.requests) == 1
    _assert_no_leak(launcher, result)


@pytest.mark.parametrize("status", [500, 429, 404, 302])
def test_other_statuses_continue_with_a_notice(
    launcher: Launcher, models_server: _ModelsServer, status: int
) -> None:
    models_server.status = status
    result = launcher.run(_config(), extra=_key_check(models_server.url))
    assert result.returncode == 0
    assert result.stdout == _text(
        _stages("Could not check the OpenAI key. Continuing.")
    )
    # A redirect is never followed, so the key cannot reach another host.
    assert len(models_server.requests) == 1
    _assert_no_leak(launcher, result)


def test_connection_refused_continues_with_a_notice(launcher: Launcher) -> None:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}/v1/models"
    result = launcher.run(_config(), extra=_key_check(url))
    assert result.returncode == 0
    assert result.stdout == _text(
        _stages("Could not check the OpenAI key. Continuing.")
    )
    assert result.stderr == VISIBLE_STDERR
    _assert_no_leak(launcher, result)


def test_key_with_a_newline_never_reaches_the_output(
    launcher: Launcher, models_server: _ModelsServer
) -> None:
    secret = f"{KEY_VALUE}\nInjected: header"
    launcher.environment["FEWIA_OPENAI_API_KEY"] = secret
    result = launcher.run(_config(), extra=_key_check(models_server.url))
    assert result.returncode == 0
    assert "Could not check the OpenAI key. Continuing." in result.stdout
    assert models_server.requests == []
    _assert_no_leak(launcher, result)


def test_skip_flag_skips_the_key_check(
    launcher: Launcher, models_server: _ModelsServer
) -> None:
    models_server.status = 401
    extra = {**_key_check(models_server.url), "FEWIA_SKIP_KEY_CHECK": "1"}
    result = launcher.run(_config(), extra=extra)
    assert result.returncode == 0
    assert result.stdout == _text(_stages())
    assert models_server.requests == []


def _bad_urls(port: int) -> list[str]:
    return [
        "https://api.openai.com/v1/models",
        "http://localhost:1/v1/models",
        "http://127.0.0.1/v1/models",
        "http://127.0.0.1:@example.invalid/v1/models",
        "http://127.0.0.1:80@example.invalid/v1/models",
        "http://127.0.0.1:abc/v1/models",
        "http://127.0.0.1.example.invalid:80/v1/models",
        f"http://127.0.0.1:{port}@127.0.0.1:{port}/v1/models",
        f"HTTP://127.0.0.1:{port}/v1/models",
    ]


@pytest.mark.parametrize("skip", ["0", "1"])
def test_non_loopback_models_url_is_rejected_before_any_request(
    launcher: Launcher, models_server: _ModelsServer, skip: str
) -> None:
    port = models_server.server_address[1]
    for url in _bad_urls(port):
        launcher.log.unlink(missing_ok=True)
        extra = {**_key_check(url), "FEWIA_SKIP_KEY_CHECK": skip}
        result = launcher.run(_config(), extra=extra)
        assert result.returncode == 1, url
        assert result.stdout == _text([CHECK_ENV, CHECK_KEY]), url
        assert result.stderr == f"{ERROR}{URL_INVALID}\n", url
        assert not launcher.log.exists(), url
        _assert_no_leak(launcher, result)
    assert models_server.requests == []


def _load_launcher() -> dict[str, Any]:
    text = LAUNCHER.read_text()
    marker = "<<'PYTHON' || exit 1\n"
    start = text.index(marker) + len(marker)
    source = text[start : text.index("\nPYTHON\n", start)]
    namespace: dict[str, Any] = {"__name__": "launcher_under_test"}
    exec(compile(source, str(LAUNCHER), "exec"), namespace)
    return namespace


@pytest.mark.parametrize(
    ("environment", "lines", "expected"),
    [
        (None, [], "https://api.openai.com/v1/models"),
        ("us", [], "https://us.api.openai.com/v1/models"),
        ("global", [], "https://api.openai.com/v1/models"),
        (None, ["FEWIA_OPENAI_REGION=us"], "https://us.api.openai.com/v1/models"),
        (
            None,
            ['FEWIA_OPENAI_REGION="us" # comment'],
            "https://us.api.openai.com/v1/models",
        ),
        ("global", ["FEWIA_OPENAI_REGION=us"], "https://api.openai.com/v1/models"),
        ("US", [], "https://api.openai.com/v1/models"),
    ],
)
def test_models_url_follows_the_openai_region(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    environment: str | None,
    lines: list[str],
    expected: str,
) -> None:
    monkeypatch.delenv("FEWIA_OPENAI_MODELS_URL", raising=False)
    monkeypatch.delenv("FEWIA_OPENAI_REGION", raising=False)
    if environment is not None:
        monkeypatch.setenv("FEWIA_OPENAI_REGION", environment)
    (tmp_path / ".env").write_text("".join(f"{line}\n" for line in lines))
    (tmp_path / ".env").chmod(0o600)
    assert _load_launcher()["models_url"](tmp_path) == expected


def test_real_compose_file_has_the_services_the_launcher_waits_for() -> None:
    yaml = pytest.importorskip("yaml")
    services = yaml.safe_load(COMPOSE.read_text())["services"]
    assert services["bootstrap"]["restart"] == "no"
    assert "healthcheck" in services["api"]
    assert "WEB_HOST_PORT:-5173" in "".join(services["web"]["ports"])


def test_real_compose_file_mounts_the_secret_in_the_worker_only() -> None:
    yaml = pytest.importorskip("yaml")
    compose = yaml.safe_load(COMPOSE.read_text())
    assert compose["secrets"]["openai_api_key"]["environment"] == (
        "FEWIA_OPENAI_API_KEY"
    )
    services = compose["services"]
    assert services["worker"]["secrets"] == [
        {"source": "openai_api_key", "target": "openai_api_key"}
    ]
    for name, service in services.items():
        if name != "worker":
            assert "secrets" not in service
    for name in ("api", "worker"):
        environment = services[name]["environment"]
        assert environment["FEWIA_OPENAI_API_KEY_FILE"] == SECRET_PATH
        assert environment["FEWIA_OPENAI_REGION"] == "${FEWIA_OPENAI_REGION:-global}"
        assert environment["FEWIA_KROGER_MODE"] == "fixture"
        assert environment["DATABASE_URL"].startswith("postgresql+psycopg://")


def test_real_compose_file_has_no_bedrock_or_global_endpoint() -> None:
    text = COMPOSE.read_text().lower()
    assert "bedrock" not in text
    assert "aws_endpoint_url:" not in text


def test_internal_services_have_no_default_host_ports() -> None:
    yaml = pytest.importorskip("yaml")
    services = yaml.safe_load(COMPOSE.read_text())["services"]
    for name in ("postgres", "floci"):
        assert "ports" not in services[name]
    assert "healthcheck" not in services["floci"]
    assert services["floci"]["image"].endswith(
        "@sha256:4e451c39c7bb88e3cd4f87e8fc0c25d5b47695a51185d521e2241fa00486e8eb"
    )
    assert services["api"]["ports"] == ["127.0.0.1:${API_HOST_PORT:-8010}:8000"]
    assert services["web"]["ports"] == ["127.0.0.1:${WEB_HOST_PORT:-5173}:8080"]
    assert services["api"]["command"][-4:] == ["--host", "0.0.0.0", "--port", "8000"]
    tools = yaml.safe_load((ROOT / "compose.tools.yaml").read_text())
    assert tools == {"services": {"floci": {"ports": ["127.0.0.1:4566:4566"]}}}


def test_admin_credentials_mount_only_into_postgres_and_bootstrap() -> None:
    yaml = pytest.importorskip("yaml")
    services = yaml.safe_load(COMPOSE.read_text())["services"]
    for name in ("api", "worker", "sync-worker"):
        service = services[name]
        assert service["user"] == (
            "${FEWIA_HOST_UID:?Run make up}:${FEWIA_HOST_GID:?Run make up}"
        )
        assert service["environment"]["DATABASE_URL"] == (
            "postgresql+psycopg://fewia_app@postgres:5432/fewia"
        )
        assert "ADMIN" not in json.dumps(service)
        assert service["volumes"] == [
            {
                "type": "bind",
                "source": "${FEWIA_LOCAL_RUNTIME_PASSWORD_FILE:?Run make up}",
                "target": "/run/fewia/database-runtime-password",
                "read_only": True,
                "bind": {"create_host_path": False},
            }
        ]
        assert service["depends_on"]["bootstrap"]["condition"] == (
            "service_completed_successfully"
        )
    postgres = services["postgres"]
    assert "POSTGRES_PASSWORD" not in postgres["environment"]
    assert postgres["environment"]["POSTGRES_USER"] == "fewia"
    assert postgres["volumes"][0] == "postgres-data:/var/lib/postgresql/data"
    assert services["bootstrap"]["volumes"][1] == postgres["volumes"][1]
    assert "http://floci:4566" in json.dumps(services["bootstrap"]["command"])


def test_live_pairing_mount_is_api_only_and_fixture_needs_none() -> None:
    yaml = pytest.importorskip("yaml")
    base = yaml.safe_load(COMPOSE.read_text())["services"]
    overlay = yaml.safe_load(COMPOSE_KROGER.read_text())["services"]
    assert "pairing" not in json.dumps(base)
    assert "pairing" not in json.dumps(overlay["worker"])
    api = overlay["api"]
    assert api["environment"]["FEWIA_KROGER_PAIRING_KEY_FILE"] == (
        "/run/fewia/kroger-pairing-key"
    )
    assert (
        "localhost:8010/grocery/kroger/callback"
        in (api["environment"]["FEWIA_KROGER_REDIRECT_URI"])
    )
    for service in overlay.values():
        for mount in service["volumes"]:
            assert mount["read_only"] is True
            assert mount["bind"]["create_host_path"] is False


def test_rotation_failure_stops_before_bootstrap_and_hides_output(
    launcher: Launcher,
) -> None:
    result = launcher.run(_config(), extra={"FAKE_ROTATION_STATUS": "1"})
    assert result.returncode == 1
    assert result.stderr.endswith(
        f"{ERROR}Internal database credential rotation failed.\n"
    )
    password = (launcher.root / ".fewia-state/database-admin-password").read_text()
    for output in (result.stdout, result.stderr):
        assert "PRIVATE_ROTATION_SENTINEL" not in output
        assert password not in output
    assert password not in launcher.log.read_text()
    assert SETUP_STAGE not in result.stdout
    calls = launcher.calls()
    assert len(calls) == 7
    assert "exec" in calls[-1]["args"]
    for call in calls:
        assert "down" not in call["args"]
        assert "--volumes" not in call["args"]
    _assert_no_leak(launcher, result)


def test_database_health_failure_stops_before_rotation(launcher: Launcher) -> None:
    result = launcher.run(_config(), extra={"FAKE_DATABASE_HEALTH": "unhealthy"})
    assert result.returncode == 1
    assert result.stderr.endswith(
        f"{ERROR}The internal database did not become healthy.\n"
    )
    assert not any("exec" in call["args"] for call in launcher.calls())


@pytest.mark.parametrize("kind", ["symlink", "public"])
def test_unsafe_env_fails_without_reading_key(launcher: Launcher, kind: str) -> None:
    path = launcher.root / ".env"
    if kind == "symlink":
        target = launcher.root / "synthetic-env"
        path.rename(target)
        path.symlink_to(target)
    else:
        path.chmod(0o644)
    result = launcher.run(_config())
    assert result.returncode == 1
    assert not launcher.log.exists()
    _assert_no_leak(launcher, result)


def test_rotation_does_not_pass_password_in_arguments_or_env(
    launcher: Launcher,
) -> None:
    result = launcher.run(_config())
    assert result.returncode == 0
    state = launcher.root / ".fewia-state"
    generated = (launcher.root / ".env0600").read_text()
    for name in (
        "database-admin-password",
        "database-runtime-password",
        "kroger-pairing-key",
    ):
        secret = (state / name).read_text()
        assert secret not in generated
        assert secret not in launcher.log.read_text()
        assert secret not in result.stdout + result.stderr
    assert not any("down" in call["args"] for call in launcher.calls())


def test_rotation_command_has_a_fixed_socket_and_role(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    password_file = tmp_path / "admin"
    password_file.write_text("A" * 32)
    password_file.chmod(0o600)
    calls: list[tuple[list[str], dict[str, object]]] = []

    def run(command: list[str], **kwargs: object) -> None:
        calls.append((command, kwargs))

    monkeypatch.setattr(subprocess, "run", run)
    namespace = _load_launcher()
    namespace["rotate_database_password"](
        ["docker", "compose"], tmp_path, {"TEST": "local"}, password_file
    )
    command, options = calls[0]
    assert command == [
        "docker",
        "compose",
        "exec",
        "-T",
        "--user",
        "postgres",
        "postgres",
        "psql",
        "-X",
        "--no-password",
        "--host",
        "/var/run/postgresql",
        "--username",
        "fewia",
        "--dbname",
        "fewia",
        "--set",
        "ON_ERROR_STOP=1",
    ]
    assert options["input"] == (
        "SET password_encryption = 'scram-sha-256';\n"
        "\\password fewia\n"
        f"{'A' * 32}\n{'A' * 32}\n"
    )
    assert options["env"] == {"TEST": "local"}
    assert options["capture_output"] is True
    assert options["timeout"] == 30
    assert "A" * 32 not in repr(command)


@pytest.mark.skipif(
    os.environ.get("FEWIA_LOCAL_DATABASE_INTEGRATION") != "1",
    reason="Set FEWIA_LOCAL_DATABASE_INTEGRATION=1 for an isolated Docker volume.",
)
def test_rotation_preserves_data_in_a_temporary_compose_volume(tmp_path: Path) -> None:
    from app.local_secret_state import prepare_local_state

    if os.getuid() == 0:
        pytest.skip("The local state requires a nonroot host user.")
    yaml = pytest.importorskip("yaml")
    state = prepare_local_state(tmp_path)
    old_password = secrets.token_hex(16)
    new_password = secrets.token_hex(16)
    while new_password == old_password:
        new_password = secrets.token_hex(16)
    state.admin.write_text(old_password)
    state.admin.chmod(0o600)
    passfiles = {"old": tmp_path / "old.pgpass", "new": tmp_path / "new.pgpass"}
    for name, password in (("old", old_password), ("new", new_password)):
        passfiles[name].touch(mode=0o600)
        passfiles[name].write_text(f"127.0.0.1:5432:fewia:fewia:{password}\n")
        passfiles[name].chmod(0o600)
    image = yaml.safe_load(COMPOSE.read_text())["services"]["postgres"]["image"]
    document = {
        "services": {
            "postgres": {
                "image": image,
                "environment": {
                    "POSTGRES_USER": "fewia",
                    "POSTGRES_DB": "fewia",
                    "POSTGRES_PASSWORD_FILE": "/run/fewia/database-admin-password",
                    "POSTGRES_HOST_AUTH_METHOD": "scram-sha-256",
                    "POSTGRES_INITDB_ARGS": "--auth-host=scram-sha-256",
                },
                "volumes": [
                    "test-data:/var/lib/postgresql/data",
                    {
                        "type": "bind",
                        "source": str(state.admin),
                        "target": "/run/fewia/database-admin-password",
                        "read_only": True,
                    },
                    *(
                        {
                            "type": "bind",
                            "source": str(path),
                            "target": f"/run/fewia/{name}.pgpass",
                            "read_only": True,
                        }
                        for name, path in passfiles.items()
                    ),
                ],
                "healthcheck": {
                    "test": ["CMD", "pg_isready", "-U", "fewia", "-d", "fewia"],
                    "interval": "1s",
                    "timeout": "5s",
                    "retries": 60,
                },
            }
        },
        "volumes": {"test-data": {}},
    }
    config = tmp_path / "compose-test.yaml"
    config.write_text(yaml.safe_dump(document))
    project = f"fewia-password-test-{uuid.uuid4().hex}"
    compose = [
        "docker",
        "compose",
        "-p",
        project,
        "-f",
        str(config),
        "--project-directory",
        str(tmp_path),
    ]
    environment = {
        name: value
        for name, value in os.environ.items()
        if not name.startswith(("FEWIA_", "COMPOSE_", "PG"))
    }

    def execute(
        arguments: list[str],
        *,
        input_text: str | None = None,
        check: bool = True,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [*compose, *arguments],
            cwd=tmp_path,
            env=environment,
            capture_output=True,
            text=True,
            input=input_text,
            check=check,
            timeout=120,
        )

    def psql(name: str) -> list[str]:
        return [
            "exec",
            "-T",
            "--user",
            "0",
            "--env",
            f"PGPASSFILE=/run/fewia/{name}.pgpass",
            "postgres",
            "psql",
            "-X",
            "--no-password",
            "--host",
            "127.0.0.1",
            "--username",
            "fewia",
            "--dbname",
            "fewia",
            "--set",
            "ON_ERROR_STOP=1",
        ]

    def assert_authentication(name: str, *, succeeds: bool) -> None:
        result = execute(
            [*psql(name), "-Atc", "SELECT current_user"],
            check=False,
        )
        if succeeds:
            assert result.returncode == 0
            assert result.stdout.strip() == "fewia"
        else:
            assert result.returncode != 0
            assert "password authentication failed" in result.stderr

    def assert_server_uid() -> None:
        result = execute(
            ["exec", "-T", "--user", "postgres", "postgres", "cat", "/proc/1/status"]
        )
        uid = next(
            line.split()[1:]
            for line in result.stdout.splitlines()
            if line.startswith("Uid:")
        )
        assert uid == ["999"] * 4

    try:
        execute(["up", "-d", "--wait", "postgres"])
        assert_server_uid()
        assert_authentication("old", succeeds=True)
        assert_authentication("new", succeeds=False)
        execute(
            [
                *psql("old"),
                "-c",
                "CREATE TABLE local_marker (value text); "
                "INSERT INTO local_marker VALUES ('kept');",
            ]
        )
        state.admin.write_text(new_password)
        execute(["up", "-d", "--force-recreate", "--wait", "postgres"])
        assert_server_uid()
        assert_authentication("old", succeeds=True)
        assert_authentication("new", succeeds=False)
        _load_launcher()["rotate_database_password"](
            compose, tmp_path, environment, state.admin
        )
        assert_authentication("old", succeeds=False)
        assert_authentication("new", succeeds=True)
        result = execute([*psql("new"), "-Atc", "SELECT value FROM local_marker"])
        assert result.stdout.strip() == "kept"
        sentinel = f"SyntheticRotation{uuid.uuid4().hex}"
        result = execute(
            psql("new"),
            input_text=(
                "SET password_encryption = 'scram-sha-256';\n"
                "\\password missing_role\n"
                f"{sentinel}\n{sentinel}\n"
            ),
            check=False,
        )
        assert result.returncode != 0
        assert 'role "missing_role" does not exist' in result.stderr
        assert sentinel not in result.stdout + result.stderr
        container = execute(["ps", "-q", "postgres"]).stdout.strip()
        assert container
        logs = subprocess.run(
            ["docker", "logs", container],
            cwd=tmp_path,
            env=environment,
            capture_output=True,
            text=True,
            check=True,
            timeout=120,
        )
        assert sentinel not in logs.stdout + logs.stderr
    finally:
        execute(["down", "--volumes"])

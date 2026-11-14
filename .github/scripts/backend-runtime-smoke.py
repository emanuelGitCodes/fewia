from __future__ import annotations

import argparse
import re
import signal
import subprocess
import sys
import time
import uuid
from types import FrameType
from typing import NoReturn

COMMAND_TIMEOUT = 15.0
STARTUP_TIMEOUT = 45.0
POLL_INTERVAL = 0.5
MODULES = ("app.worker", "app.bootstrap_demo", "app.bootstrap_hosting")

RUNTIME_PROBE = """
import os
from pathlib import Path

if os.getuid() == 0 or os.geteuid() == 0:
    raise SystemExit("The runtime user is root")
# Inspect files directly in PATH and the fixed directories below.
directories: list[str] = os.get_exec_path() + [
    "/", "/bin", "/sbin", "/usr/bin", "/usr/sbin", "/usr/local/bin", "/usr/local/sbin"
]
if any(
    (Path(directory) / name).is_file()
    for directory in directories
    for name in ("uv", "uvx")
):
    raise SystemExit("The runtime contains uv")
"""

HEALTH_PROBE = """
import http.client
import json

connection = http.client.HTTPConnection("127.0.0.1", 8000, timeout=2)
try:
    connection.request("GET", "/healthz")
    response = connection.getresponse()
    if response.status != 200 or json.loads(response.read(4096)) != {"status": "ok"}:
        raise SystemExit("The API health response is invalid")
finally:
    connection.close()
"""


def docker(
    *args: str, check: bool = True, timeout: float = COMMAND_TIMEOUT
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["docker", *args],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=False,
        timeout=timeout,
    )
    if check and result.returncode:
        raise RuntimeError(f"Docker {args[0]} failed (exit {result.returncode})")
    return result


def wait_for_health(container: str) -> None:
    deadline = time.monotonic() + STARTUP_TIMEOUT
    while (remaining := deadline - time.monotonic()) > 0:
        running = docker(
            "inspect",
            "--format",
            "{{.State.Running}}",
            container,
            timeout=min(COMMAND_TIMEOUT, remaining),
        )
        if running.stdout.strip() != "true":
            raise RuntimeError(
                "The default backend command exited before health passed"
            )
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        result = docker(
            "exec",
            container,
            "python",
            "-B",
            "-c",
            HEALTH_PROBE,
            check=False,
            timeout=min(COMMAND_TIMEOUT, remaining),
        )
        if result.returncode == 0:
            return
        time.sleep(min(POLL_INTERVAL, max(0, deadline - time.monotonic())))
    raise RuntimeError(
        "The backend did not return HTTP 200 and health JSON before timeout"
    )


def smoke(image_id: str) -> None:
    if re.fullmatch(r"sha256:[0-9a-f]{64}", image_id) is None:
        raise ValueError("Expected one exact sha256 image ID")
    user = docker("image", "inspect", "--format", "{{.Config.User}}", image_id)
    identity = user.stdout.strip().split(":", 1)[0]
    if re.fullmatch(r"[0-9]+", identity) is None or int(identity) <= 0:
        raise RuntimeError("The image MUST configure a positive numeric runtime UID")

    container = "fewia-backend-smoke-" + uuid.uuid4().hex
    failed = True
    try:
        docker(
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
            image_id,
        )
        docker("start", container)
        wait_for_health(container)
        runtime = docker(
            "exec", container, "python", "-B", "-c", RUNTIME_PROBE, check=False
        )
        if runtime.returncode:
            raise RuntimeError(
                f"The independent uv/nonroot probe failed (exit {runtime.returncode})"
            )
        for module in MODULES:
            help_result = docker(
                "exec", container, "python", "-B", "-m", module, "--help", check=False
            )
            if help_result.returncode:
                raise RuntimeError(
                    f"{module} --help failed (exit {help_result.returncode})"
                )
        failed = False
    finally:
        handlers = {
            signum: signal.signal(signum, signal.SIG_IGN)
            for signum in (signal.SIGINT, signal.SIGTERM)
        }
        try:
            docker("rm", "--force", container)
        except (RuntimeError, OSError, subprocess.TimeoutExpired):
            if not failed:
                raise
            print("Backend smoke container cleanup failed", file=sys.stderr)
        finally:
            for signum, handler in handlers.items():
                signal.signal(signum, handler)


def interrupt(signum: int, frame: FrameType | None) -> NoReturn:
    raise KeyboardInterrupt


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the built backend runtime.")
    parser.add_argument("image_id")
    args = parser.parse_args(argv)
    previous = signal.signal(signal.SIGTERM, interrupt)
    try:
        smoke(args.image_id)
    except KeyboardInterrupt:
        print("Backend runtime smoke interrupted", file=sys.stderr)
        return 130
    except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired) as error:
        print(f"Backend runtime smoke failed: {error}", file=sys.stderr)
        return 1
    finally:
        signal.signal(signal.SIGTERM, previous)
    print("Backend runtime smoke passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Run the pinned native workflow validator in this repository's win-64 environment."""

from __future__ import annotations

import hashlib
import io
import json
import platform
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ARCHIVE_URL = "https://github.com/kjanat/actionlint/releases/download/v1.17.1/actionlint_1.17.1_windows_amd64.zip"
ARCHIVE_SHA256 = "7a0e1a2466029df6b57e0e2690951a05339d05155fb7a4be80a8b14dc81586b8"
MAX_ARCHIVE_BYTES = 4 * 1024 * 1024
MAX_BINARY_BYTES = 16 * 1024 * 1024


def verified_executable(payload: bytes, destination: Path) -> Path:
    """Verify the fixed release archive before extracting its one executable."""
    if len(payload) > MAX_ARCHIVE_BYTES:
        raise ValueError("actionlint archive budget exceeded")
    if hashlib.sha256(payload).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("actionlint archive checksum mismatch")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        if archive.namelist().count("actionlint.exe") != 1:
            raise ValueError("actionlint executable member missing or ambiguous")
        member = archive.getinfo("actionlint.exe")
        if member.is_dir() or not 0 < member.file_size <= MAX_BINARY_BYTES:
            raise ValueError("actionlint executable budget exceeded")
        executable_bytes = archive.read(member)
    executable = destination / "actionlint.exe"
    executable.write_bytes(executable_bytes)
    return executable


def main() -> int:
    if sys.platform != "win32" or platform.machine().lower() not in {"amd64", "x86_64"}:
        print("The declared actionlint runtime is win-64.", file=sys.stderr)
        return 2
    try:
        with urllib.request.urlopen(ARCHIVE_URL, timeout=60) as response:
            payload = response.read(MAX_ARCHIVE_BYTES + 1)
        with tempfile.TemporaryDirectory(prefix="hpo-actionlint-") as directory:
            executable = verified_executable(payload, Path(directory))
            print(
                json.dumps(
                    {
                        "tool": "kjanat/actionlint",
                        "version": "1.17.1",
                        "archive_sha256": ARCHIVE_SHA256,
                        "archive_bytes": len(payload),
                        "executable_sha256": hashlib.sha256(executable.read_bytes()).hexdigest(),
                        "checksum_verified": True,
                    },
                    sort_keys=True,
                ),
                flush=True,
            )
            subprocess.run([str(executable), "-version"], check=True, timeout=30)
            # Preserve actionlint's default discovery and every enabled rule.
            return subprocess.run([str(executable)], check=False, timeout=120).returncode
    except (OSError, ValueError, zipfile.BadZipFile, subprocess.SubprocessError) as error:
        print(f"actionlint failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

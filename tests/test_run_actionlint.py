"""Authored transport fixtures; native Windows lint remains a hosted gate."""

from __future__ import annotations

import hashlib
import io
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from scripts import run_actionlint


def archive_bytes(name: str = "actionlint.exe", content: bytes = b"authored test executable") -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(name, content)
        archive.writestr("README.md", b"must not be extracted")
    return buffer.getvalue()


class ActionlintTests(unittest.TestCase):
    def test_checksum_mismatch_does_not_create_executable(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            with self.assertRaisesRegex(ValueError, "checksum"):
                run_actionlint.verified_executable(archive_bytes(), destination)
            self.assertEqual(list(destination.iterdir()), [])

    def test_archive_budget_precedes_parsing(self) -> None:
        with (
            tempfile.TemporaryDirectory() as directory,
            mock.patch.object(run_actionlint, "MAX_ARCHIVE_BYTES", 8),
            self.assertRaisesRegex(ValueError, "archive budget"),
        ):
            run_actionlint.verified_executable(b"not a zip", Path(directory))

    def test_missing_executable_is_refused(self) -> None:
        payload = archive_bytes("different.exe")
        with (
            tempfile.TemporaryDirectory() as directory,
            mock.patch.object(run_actionlint, "ARCHIVE_SHA256", hashlib.sha256(payload).hexdigest()),
            self.assertRaisesRegex(ValueError, "executable member"),
        ):
            run_actionlint.verified_executable(payload, Path(directory))

    def test_binary_budget_precedes_extraction(self) -> None:
        payload = archive_bytes(content=b"too large")
        with (
            tempfile.TemporaryDirectory() as directory,
            mock.patch.object(run_actionlint, "ARCHIVE_SHA256", hashlib.sha256(payload).hexdigest()),
            mock.patch.object(run_actionlint, "MAX_BINARY_BYTES", 8),
        ):
            destination = Path(directory)
            with self.assertRaisesRegex(ValueError, "executable budget"):
                run_actionlint.verified_executable(payload, destination)
            self.assertEqual(list(destination.iterdir()), [])

    def test_only_verified_executable_is_extracted(self) -> None:
        payload = archive_bytes()
        with (
            tempfile.TemporaryDirectory() as directory,
            mock.patch.object(run_actionlint, "ARCHIVE_SHA256", hashlib.sha256(payload).hexdigest()),
        ):
            destination = Path(directory)
            executable = run_actionlint.verified_executable(payload, destination)
            self.assertEqual(executable.read_bytes(), b"authored test executable")
            self.assertEqual(list(destination.iterdir()), [executable])

    def test_unsupported_platform_never_downloads(self) -> None:
        with (
            mock.patch.object(run_actionlint.sys, "platform", "linux"),
            mock.patch.object(run_actionlint.urllib.request, "urlopen") as download,
            mock.patch.object(run_actionlint.subprocess, "run") as execute,
            mock.patch.object(run_actionlint.sys, "stderr", io.StringIO()),
        ):
            self.assertEqual(run_actionlint.main(), 2)
        download.assert_not_called()
        execute.assert_not_called()

    def test_bad_download_never_executes(self) -> None:
        with (
            mock.patch.object(run_actionlint.sys, "platform", "win32"),
            mock.patch.object(run_actionlint.urllib.request, "urlopen", return_value=io.BytesIO(b"wrong")),
            mock.patch.object(run_actionlint.subprocess, "run") as execute,
            mock.patch.object(run_actionlint.sys, "stderr", io.StringIO()),
        ):
            self.assertEqual(run_actionlint.main(), 2)
        execute.assert_not_called()

    def test_unsupported_architecture_never_downloads(self) -> None:
        with (
            mock.patch.object(run_actionlint.sys, "platform", "win32"),
            mock.patch("platform.machine", return_value="ARM64"),
            mock.patch.object(run_actionlint.urllib.request, "urlopen", return_value=io.BytesIO(b"wrong")) as download,
            mock.patch.object(run_actionlint.subprocess, "run") as execute,
            mock.patch.object(run_actionlint.sys, "stderr", io.StringIO()),
        ):
            self.assertEqual(run_actionlint.main(), 2)
        download.assert_not_called()
        execute.assert_not_called()

    def test_native_lint_exit_and_default_arguments_are_preserved(self) -> None:
        payload = archive_bytes()
        with (
            mock.patch.object(run_actionlint.sys, "platform", "win32"),
            mock.patch.object(run_actionlint, "ARCHIVE_SHA256", hashlib.sha256(payload).hexdigest()),
            mock.patch.object(run_actionlint.urllib.request, "urlopen", return_value=io.BytesIO(payload)) as download,
            mock.patch.object(
                run_actionlint.subprocess,
                "run",
                side_effect=[subprocess.CompletedProcess([], 0), subprocess.CompletedProcess([], 7)],
            ) as execute,
            mock.patch.object(run_actionlint.sys, "stdout", io.StringIO()),
        ):
            self.assertEqual(run_actionlint.main(), 7)
        download.assert_called_once_with(run_actionlint.ARCHIVE_URL, timeout=60)
        first, second = execute.call_args_list
        executable = first.args[0][0]
        self.assertEqual(first.args[0], [executable, "-version"])
        self.assertEqual(second.args[0], [executable])
        self.assertEqual(second.kwargs, {"check": False, "timeout": 120})
        self.assertFalse(Path(executable).exists())

    def test_failed_version_check_does_not_run_lint(self) -> None:
        payload = archive_bytes()
        with (
            mock.patch.object(run_actionlint.sys, "platform", "win32"),
            mock.patch.object(run_actionlint, "ARCHIVE_SHA256", hashlib.sha256(payload).hexdigest()),
            mock.patch.object(run_actionlint.urllib.request, "urlopen", return_value=io.BytesIO(payload)),
            mock.patch.object(
                run_actionlint.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "authored-fixture")
            ) as execute,
            mock.patch.object(run_actionlint.sys, "stdout", io.StringIO()),
            mock.patch.object(run_actionlint.sys, "stderr", io.StringIO()),
        ):
            self.assertEqual(run_actionlint.main(), 2)
        self.assertEqual(execute.call_count, 1)


if __name__ == "__main__":
    unittest.main()

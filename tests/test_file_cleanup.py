"""Deterministic unit tests for core.file_cleanup.unlink_if_present."""

from __future__ import annotations

import os
import tempfile

from core.file_cleanup import FileCleanupError, unlink_if_present


def test_unlink_if_present_deletes_existing_file_and_is_idempotent() -> None:
    with tempfile.TemporaryDirectory() as root:
        target = os.path.join(root, "artifact.wav")
        with open(target, "wb") as handle:
            handle.write(b"data")

        assert unlink_if_present(target) is True
        assert not os.path.exists(target)
        assert unlink_if_present(target) is False


def test_unlink_if_present_raises_file_cleanup_error_on_non_enoent() -> None:
    with tempfile.TemporaryDirectory() as root:
        subdir = os.path.join(root, "dir")
        os.makedirs(subdir)

        try:
            unlink_if_present(subdir)
        except FileCleanupError as exc:
            assert isinstance(exc.__cause__, OSError)
        else:
            raise AssertionError("expected FileCleanupError when unlinking a directory")

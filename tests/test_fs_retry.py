"""Deterministic unit tests for transient filesystem lock retries."""

from __future__ import annotations

import errno
from unittest.mock import patch

from core import fs_retry


class _WinOSError(OSError):
    def __init__(self, winerror: int, err: int | None = None) -> None:
        super().__init__(err, f"winerror {winerror}")
        self.winerror = winerror


def test_is_transient_lock_matches_lock_errnos() -> None:
    for code in (errno.EACCES, errno.EPERM, errno.EBUSY, errno.ENOTEMPTY):
        assert fs_retry.is_transient_lock(OSError(code, "locked")) is True


def test_is_transient_lock_matches_windows_sharing_errors() -> None:
    for winerror in (5, 32, 33):
        assert fs_retry.is_transient_lock(_WinOSError(winerror, errno.EINVAL)) is True


def test_is_transient_lock_rejects_non_lock_errors() -> None:
    for code in (errno.ENOENT, errno.EXDEV, errno.ENOSPC, errno.EINVAL, errno.EIO):
        assert fs_retry.is_transient_lock(OSError(code, "not a lock")) is False


def test_retry_on_lock_returns_immediately_on_success() -> None:
    calls = 0

    def op() -> str:
        nonlocal calls
        calls += 1
        return "ok"

    with patch.object(fs_retry.time, "sleep") as sleep:
        assert fs_retry.retry_on_lock(op) == "ok"

    assert calls == 1
    sleep.assert_not_called()


def test_retry_on_lock_retries_transient_errors_with_configured_delays() -> None:
    attempts = [
        OSError(errno.EBUSY, "busy"),
        _WinOSError(32, None),
        "done",
    ]
    seen = 0

    def op() -> str:
        nonlocal seen
        result = attempts[seen]
        seen += 1
        if isinstance(result, BaseException):
            raise result
        return result

    with patch.object(fs_retry.time, "sleep") as sleep:
        assert fs_retry.retry_on_lock(op) == "done"

    assert seen == 3
    assert [call.args[0] for call in sleep.call_args_list] == list(
        fs_retry.LOCK_RETRY_DELAYS[:2]
    )


def test_retry_on_lock_reraises_non_lock_oserror_without_sleeping() -> None:
    calls = 0

    def op() -> None:
        nonlocal calls
        calls += 1
        raise OSError(errno.ENOENT, "missing")

    with patch.object(fs_retry.time, "sleep") as sleep:
        try:
            fs_retry.retry_on_lock(op)
        except OSError as exc:
            assert exc.errno == errno.ENOENT
        else:
            raise AssertionError("expected ENOENT OSError to propagate")

    assert calls == 1
    sleep.assert_not_called()


def test_retry_on_lock_reraises_final_lock_error_after_all_delays() -> None:
    calls = 0

    def op() -> None:
        nonlocal calls
        calls += 1
        raise OSError(errno.EACCES, f"locked #{calls}")

    with patch.object(fs_retry.time, "sleep") as sleep:
        try:
            fs_retry.retry_on_lock(op)
        except OSError as exc:
            assert exc.errno == errno.EACCES
            assert f"locked #{len(fs_retry.LOCK_RETRY_DELAYS) + 1}" in str(exc)
        else:
            raise AssertionError("expected final lock OSError to propagate")

    assert calls == len(fs_retry.LOCK_RETRY_DELAYS) + 1
    assert [call.args[0] for call in sleep.call_args_list] == list(
        fs_retry.LOCK_RETRY_DELAYS
    )


def test_retry_on_lock_does_not_catch_non_oserror() -> None:
    calls = 0

    def op() -> None:
        nonlocal calls
        calls += 1
        raise RuntimeError("boom")

    with patch.object(fs_retry.time, "sleep") as sleep:
        try:
            fs_retry.retry_on_lock(op)
        except RuntimeError as exc:
            assert str(exc) == "boom"
        else:
            raise AssertionError("expected RuntimeError to propagate")

    assert calls == 1
    sleep.assert_not_called()

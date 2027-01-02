"""Deterministic unit tests for finite ASR transcription budget edge cases."""

from __future__ import annotations

import math
import os
from unittest.mock import patch

from core import asr_budget


def _with_env(**values: str):
    env = {k: v for k, v in os.environ.items() if k not in {
        "OMNIVOICE_ASR_TRANSCRIBE_TIMEOUT_S",
        "OMNIVOICE_ASR_TIMEOUT_REALTIME_FACTOR",
    }}
    env.update(values)
    return patch.dict(os.environ, env, clear=True)


def test_invalid_or_non_positive_duration_returns_floor() -> None:
    with _with_env():
        for bad in (None, 0, -1, -120.5, "not-a-number", math.nan, math.inf, -math.inf):
            assert asr_budget.transcribe_budget_s(bad) == asr_budget.DEFAULT_TRANSCRIBE_S


def test_floor_s_override_replaces_env_only_when_finite_and_positive() -> None:
    with _with_env(OMNIVOICE_ASR_TRANSCRIBE_TIMEOUT_S="120"):
        assert asr_budget.transcribe_budget_s(10, floor_s=45.0) == 45.0
        for bad in (None, 0, -10.0, math.nan, math.inf, -math.inf):
            assert asr_budget.transcribe_budget_s(10, floor_s=bad) == 120.0


def test_invalid_timeout_env_falls_back_to_default() -> None:
    for bad in ("", "abc", "0", "-5", "nan", "inf", "-inf"):
        with _with_env(OMNIVOICE_ASR_TRANSCRIBE_TIMEOUT_S=bad):
            assert asr_budget.transcribe_budget_s(10) == asr_budget.DEFAULT_TRANSCRIBE_S


def test_zero_realtime_factor_disables_scaling() -> None:
    with _with_env(OMNIVOICE_ASR_TIMEOUT_REALTIME_FACTOR="0"):
        assert asr_budget.transcribe_budget_s(10_000) == asr_budget.DEFAULT_TRANSCRIBE_S


def test_invalid_realtime_factor_falls_back_to_default() -> None:
    for bad in ("", "abc", "-1", "nan", "inf", "-inf"):
        with _with_env(OMNIVOICE_ASR_TIMEOUT_REALTIME_FACTOR=bad):
            assert asr_budget.transcribe_budget_s(200) == 200 * asr_budget.DEFAULT_REALTIME_FACTOR


def test_overflowing_scaled_duration_returns_floor() -> None:
    with _with_env(OMNIVOICE_ASR_TIMEOUT_REALTIME_FACTOR="1e308"):
        assert asr_budget.transcribe_budget_s(1e308) == asr_budget.DEFAULT_TRANSCRIBE_S
        assert asr_budget.transcribe_budget_s(10**400) == asr_budget.DEFAULT_TRANSCRIBE_S

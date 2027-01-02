"""A blocked event loop must leave a thread dump naming the blocker."""
import asyncio
import math
import time

from core.loop_stall_monitor import (
    _DEFAULT_THRESHOLD_S,
    stall_threshold,
    start_loop_stall_monitor,
)


def test_dumps_once_when_loop_is_blocked():
    dumps = []

    async def scenario():
        stop = start_loop_stall_monitor(threshold=0.3, poll=0.05, dump=lambda: dumps.append(1))
        await asyncio.sleep(0.2)
        time.sleep(0.9)  # the synchronous call that blocks /health
        await asyncio.sleep(0.2)
        stop.set()

    asyncio.run(scenario())
    assert len(dumps) == 1


def test_silent_when_loop_is_healthy():
    dumps = []

    async def scenario():
        stop = start_loop_stall_monitor(threshold=0.3, poll=0.05, dump=lambda: dumps.append(1))
        await asyncio.sleep(0.6)
        stop.set()

    asyncio.run(scenario())
    assert dumps == []


def test_disabled_by_zero(monkeypatch):
    monkeypatch.setenv("OMNIVOICE_LOOP_STALL_S", "0")
    assert start_loop_stall_monitor(loop=object()) is None


def test_non_finite_or_invalid_env_falls_back_to_default(monkeypatch):
    for raw in ("nan", "inf", "-inf", "abc"):
        monkeypatch.setenv("OMNIVOICE_LOOP_STALL_S", raw)
        assert stall_threshold() == _DEFAULT_THRESHOLD_S


def test_non_finite_explicit_threshold_disables_monitor():
    for bad in (math.nan, math.inf, -math.inf):
        assert start_loop_stall_monitor(loop=object(), threshold=bad) is None

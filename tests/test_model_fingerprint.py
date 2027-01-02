"""Deterministic unit tests for core.model_fingerprint.tree_fingerprint."""

from __future__ import annotations

import os
import tempfile

from core.model_fingerprint import tree_fingerprint


def test_empty_or_none_path_returns_single_element_tuple() -> None:
    assert tree_fingerprint(None) == (None,)
    assert tree_fingerprint("") == ("",)


def test_stable_snapshot_matches_and_detects_modifications() -> None:
    with tempfile.TemporaryDirectory() as root:
        nested = os.path.join(root, "sub")
        os.makedirs(nested)
        weights = os.path.join(nested, "model.bin")
        with open(weights, "wb") as handle:
            handle.write(b"abc")

        first = tree_fingerprint(root)
        assert tree_fingerprint(root) == first

        # Size change invalidates snapshot.
        with open(weights, "wb") as handle:
            handle.write(b"abcd")
        second = tree_fingerprint(root)
        assert second != first

        # mtime change with identical size invalidates snapshot.
        stat = os.stat(weights)
        os.utime(weights, ns=(stat.st_atime_ns, stat.st_mtime_ns + 1_000_000))
        third = tree_fingerprint(root)
        assert third != second

        # Added file invalidates snapshot.
        with open(os.path.join(root, "config.json"), "wb") as handle:
            handle.write(b"{}")
        assert tree_fingerprint(root) != third


def test_max_entries_overflow_returns_non_matching_sentinel() -> None:
    with tempfile.TemporaryDirectory() as root:
        for index in range(3):
            with open(os.path.join(root, f"f{index}.bin"), "wb") as handle:
                handle.write(b"x")

        assert tree_fingerprint(root, max_entries=2) != tree_fingerprint(root, max_entries=2)
        assert tree_fingerprint(root, max_entries=10) == tree_fingerprint(root, max_entries=10)


def test_missing_or_unreadable_path_never_matches() -> None:
    with tempfile.TemporaryDirectory() as root:
        missing = os.path.join(root, "does-not-exist")
        assert tree_fingerprint(missing) != tree_fingerprint(missing)

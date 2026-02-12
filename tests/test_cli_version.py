"""Tests for the --version CLI flag (Issue #35)."""

import importlib.metadata
from unittest.mock import patch

import pytest


def test_get_version_from_metadata():
    """get_version() returns installed package version when available."""
    from pocketclaw.__main__ import get_version

    with patch("importlib.metadata.version", return_value="0.3.0"):
        assert get_version() == "0.3.0"


def test_get_version_fallback():
    """get_version() falls back to __version__ when package is not installed."""
    from pocketclaw.__main__ import get_version

    with patch(
        "importlib.metadata.version",
        side_effect=importlib.metadata.PackageNotFoundError("pocketpaw"),
    ):
        version = get_version()
        # Should fall back to __version__ from __init__.py
        assert version  # not empty
        assert isinstance(version, str)


def test_version_flag_output(capsys):
    """--version prints 'pocketpaw vX.Y.Z' and exits."""
    from pocketclaw.__main__ import main

    with (
        patch("sys.argv", ["pocketpaw", "--version"]),
        patch("pocketclaw.__main__.get_version", return_value="0.3.0"),
        pytest.raises(SystemExit, match="0"),
    ):
        main()

    captured = capsys.readouterr()
    assert captured.out.strip() == "pocketpaw v0.3.0"

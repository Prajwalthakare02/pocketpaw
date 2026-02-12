"""Standalone verification for --version flag (Issue #35)."""
import importlib.metadata
import io
import sys
from unittest.mock import patch


def test_get_version():
    """Test get_version() returns the installed version."""
    from pocketclaw.__main__ import get_version

    v = get_version()
    assert v, "version is empty"
    assert isinstance(v, str)
    print(f"  PASS: get_version() => {v}")


def test_get_version_fallback():
    """Test fallback when package metadata is unavailable."""
    from pocketclaw.__main__ import get_version

    with patch(
        "importlib.metadata.version",
        side_effect=importlib.metadata.PackageNotFoundError("pocketpaw"),
    ):
        v = get_version()
        assert v == "0.3.0", f"Expected fallback '0.3.0', got '{v}'"
        print(f"  PASS: fallback => {v}")


def test_version_flag_output():
    """Test --version prints 'pocketpaw vX.Y.Z'."""
    from pocketclaw.__main__ import main

    old_argv = sys.argv
    old_stdout = sys.stdout
    try:
        sys.argv = ["pocketpaw", "--version"]
        sys.stdout = io.StringIO()
        try:
            main()
        except SystemExit:
            pass
        output = sys.stdout.getvalue().strip()
    finally:
        sys.argv = old_argv
        sys.stdout = old_stdout

    assert output.startswith("pocketpaw v"), f"Wrong format: '{output}'"
    print(f"  PASS: --version => '{output}'")


if __name__ == "__main__":
    print("Running --version verification tests...\n")
    test_get_version()
    test_get_version_fallback()
    test_version_flag_output()
    print("\nAll tests PASSED!")

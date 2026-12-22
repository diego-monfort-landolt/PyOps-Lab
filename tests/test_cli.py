import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = PROJECT_ROOT / "src"


def run_cli(*arguments):
    """Run the PyOps-Lab CLI and capture its output."""
    import os

    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(SOURCE_DIR)

    return subprocess.run(
        [sys.executable, "-m", "pyops_lab", *arguments],
        capture_output=True,
        text=True,
        env=environment,
        check=False,
    )


def test_cli_help():
    result = run_cli("--help")

    assert result.returncode == 0
    assert "PyOps Lab" in result.stdout


def test_cli_version():
    result = run_cli("--version")

    assert result.returncode == 0
    assert "0.1.0" in result.stdout


def test_cli_health_warning():
    result = run_cli("health", "--disk", "80")

    assert result.returncode == 0
    assert "Status: WARNING" in result.stdout


def test_cli_invalid_disk_usage():
    result = run_cli("health", "--disk", "120")

    assert result.returncode != 0
    assert "error:" in result.stderr.lower()
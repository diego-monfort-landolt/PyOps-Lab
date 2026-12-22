from datetime import datetime

import pytest

from pyops_lab.advanced_log_analyzer import parse_log_line


def test_parse_valid_log_line():
    line = "2026-01-15 10:32:45 ERROR Database connection failed"

    result = parse_log_line(line)

    assert result["timestamp"] == datetime(2026, 1, 15, 10, 32, 45)
    assert result["level"] == "ERROR"
    assert result["message"] == "Database connection failed"


def test_parse_invalid_log_level():
    line = "2026-01-15 10:32:45 DEBUG Application started"

    with pytest.raises(ValueError, match="Invalid log level"):
        parse_log_line(line)


def test_parse_invalid_timestamp():
    line = "2026-99-15 10:32:45 ERROR Invalid date"

    with pytest.raises(ValueError):
        parse_log_line(line)


def test_parse_incomplete_log_line():
    line = "2026-01-15 ERROR"

    with pytest.raises(ValueError, match="Invalid log format"):
        parse_log_line(line)
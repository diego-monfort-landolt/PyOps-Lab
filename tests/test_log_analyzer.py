from pyops_lab.log_analyzer import analyze_logs


def test_log_analyzer_counts():
    logs = [
        "2026-01-01 10:00:00 INFO Application started",
        "2026-01-01 10:01:00 ERROR Connection failed",
        "2026-01-01 10:02:00 WARNING High CPU usage",
        "2026-01-01 10:03:00 ERROR Authentication failed"
    ]

    result = analyze_logs(logs)

    assert result["INFO"] == 1
    assert result["WARNING"] == 1
    assert result["ERROR"] == 2
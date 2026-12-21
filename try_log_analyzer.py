from src.pyops_lab.log_analyzer import analyze_logs

# Synthetic test data
logs = [
    "2026-01-01 10:00:00 INFO Application started",
    "2026-01-01 10:01:00 ERROR Connection failed",
    "2026-01-01 10:02:00 WARNING High CPU usage",
    "2026-01-01 10:03:00 ERROR Authentication failed"
]

result = analyze_logs(logs)

print("=== PyOps Lab Log Analyzer ===")
print(result)
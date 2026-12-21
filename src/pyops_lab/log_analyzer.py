def analyze_logs(log_lines):
    """
    Analyze synthetic log entries and count severity levels.
    """

    results = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    for line in log_lines:
        parts = line.split()

        if len(parts) < 3:
            continue

        level = parts[2]

        if level in results:
            results[level] += 1

    return results
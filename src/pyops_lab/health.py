def check_disk_usage(usage_percent):
    """
    Check disk usage and return a health status.

    Args:
        usage_percent: Disk usage between 0 and 100.

    Returns:
        OK, WARNING or CRITICAL.
    """

    if not 0 <= usage_percent <= 100:
        raise ValueError("Disk usage must be between 0 and 100")

    if usage_percent >= 90:
        return "CRITICAL"

    if usage_percent >= 75:
        return "WARNING"

    return "OK"
from datetime import datetime


def parse_log_line(line):
    """
    Parse a structured log line.

    Expected format:
    YYYY-MM-DD HH:MM:SS LEVEL Message
    """
    parts = line.strip().split(" ", 3)

    if len(parts) != 4:
        raise ValueError("Invalid log format")

    date_part, time_part, level, message = parts

    timestamp = datetime.strptime(
        f"{date_part} {time_part}",
        "%Y-%m-%d %H:%M:%S"
    )

    valid_levels = {"INFO", "WARNING", "ERROR"}

    if level not in valid_levels:
        raise ValueError(f"Invalid log level: {level}")

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message
    }
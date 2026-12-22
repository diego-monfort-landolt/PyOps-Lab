"""Security event analysis and suspicious login detection."""

from collections import defaultdict, deque
from datetime import UTC, datetime, timedelta
from ipaddress import ip_address
from typing import Any

VALID_EVENTS = {
    "LOGIN_SUCCESS",
    "LOGIN_FAILED",
}


def parse_timestamp(value: str) -> datetime:
    """Parse an ISO 8601 timestamp and normalize it to UTC."""
    if not isinstance(value, str):
        raise ValueError("Timestamp must be a string")

    try:
        timestamp = datetime.fromisoformat(
            value
        )
    except ValueError as error:
        raise ValueError("Invalid timestamp format") from error

    if timestamp.tzinfo is None:
        raise ValueError("Timestamp must include timezone information")

    return timestamp.astimezone(UTC)


def validate_event(event: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize a security event."""
    if not isinstance(event, dict):
        raise ValueError("Security event must be a dictionary")

    required_fields = {
        "timestamp",
        "user",
        "event",
        "source_ip",
    }

    missing_fields = required_fields - event.keys()

    if missing_fields:
        raise ValueError(
            f"Missing required fields: {sorted(missing_fields)}"
        )

    timestamp = parse_timestamp(event["timestamp"])

    user = event["user"]

    if not isinstance(user, str) or not user.strip():
        raise ValueError("User must be a non-empty string")

    event_type = event["event"]

    if event_type not in VALID_EVENTS:
        raise ValueError(f"Unsupported event type: {event_type}")

    try:
        source_ip = str(ip_address(event["source_ip"]))
    except (ValueError, TypeError) as error:
        raise ValueError("Invalid source IP address") from error

    return {
        "timestamp": timestamp,
        "user": user.strip(),
        "event": event_type,
        "source_ip": source_ip,
    }


def analyze_security_logs(
    events: list[dict[str, Any]],
    threshold: int = 5,
    window_minutes: int = 10,
) -> dict[str, Any]:
    """
    Analyze authentication events and detect repeated failed logins.

    Detection is grouped by user and source IP address.
    """
    if isinstance(threshold, bool) or not isinstance(threshold, int):
        raise ValueError("Threshold must be a positive integer")

    if threshold < 1:
        raise ValueError("Threshold must be a positive integer")

    if isinstance(window_minutes, bool) or not isinstance(
        window_minutes, int
    ):
        raise ValueError("Window must be a positive integer")

    if window_minutes < 1:
        raise ValueError("Window must be a positive integer")

    if not isinstance(events, list):
        raise ValueError("Events must be provided as a list")

    normalized_events = [
        validate_event(event)
        for event in events
    ]

    normalized_events.sort(
        key=lambda event: event["timestamp"]
    )

    failed_logins = 0
    successful_logins = 0

    failed_attempts = defaultdict(deque)
    alerts = []

    window = timedelta(minutes=window_minutes)

    for event in normalized_events:
        event_type = event["event"]

        if event_type == "LOGIN_SUCCESS":
            successful_logins += 1
            continue

        failed_logins += 1

        key = (
            event["user"],
            event["source_ip"],
        )

        attempts = failed_attempts[key]

        cutoff = event["timestamp"] - window

        while attempts and attempts[0] < cutoff:
            attempts.popleft()

        attempts.append(event["timestamp"])

        if len(attempts) == threshold:
            alerts.append({
                "severity": "HIGH",
                "type": "REPEATED_FAILED_LOGINS",
                "user": event["user"],
                "source_ip": event["source_ip"],
                "failed_attempts": len(attempts),
                "window_minutes": window_minutes,
                "detected_at": event["timestamp"].isoformat(),
                "description": (
                    "Repeated failed login attempts detected "
                    "within the configured time window."
                ),
            })

    return {
        "total_events": len(normalized_events),
        "failed_logins": failed_logins,
        "successful_logins": successful_logins,
        "alerts": alerts,
        "alert_count": len(alerts),
    }
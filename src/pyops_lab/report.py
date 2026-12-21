import json
from pathlib import Path


def export_report(data, output_file):
    """
    Export a dictionary as a formatted JSON report.

    Args:
        data: Dictionary containing report information.
        output_file: Destination path for the JSON file.
    """
    output_path = Path(output_file)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
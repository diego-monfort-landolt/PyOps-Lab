import json
from pathlib import Path


def export_report(data, output_file):
    """
    Export a dictionary as a formatted JSON report.

    Existing files are never overwritten.

    Args:
        data: Dictionary containing report information.
        output_file: Destination path for the JSON file.

    Raises:
        FileExistsError: If the destination file already exists.
    """
    output_path = Path(output_file)

    with output_path.open("x", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
def test_export_report_does_not_overwrite_existing_file(tmp_path):
    output_file = tmp_path / "report.json"

    output_file.write_text(
        '{"original": true}',
        encoding="utf-8"
    )

    original_content = output_file.read_text(encoding="utf-8")

    try:
        export_report({"new": "data"}, output_file)
    except FileExistsError:
        pass
    else:
        raise AssertionError("Expected FileExistsError")

    assert output_file.read_text(encoding="utf-8") == original_content
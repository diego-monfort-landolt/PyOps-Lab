import json

import pytest

from pyops_lab.report import export_report


def test_export_report(tmp_path):
    """Verify that a JSON report is created successfully."""

    # Synthetic test data
    data = {
        "total_logs": 4,
        "info": 1,
        "warnings": 1,
        "errors": 2,
        "status": "WARNING",
    }

    output_file = tmp_path / "report.json"

    export_report(data, output_file)

    assert output_file.exists()

    with output_file.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == data


def test_export_report_does_not_overwrite_existing_file(tmp_path):
    """Verify that existing files cannot be overwritten."""

    output_file = tmp_path / "report.json"

    # Create an existing file with synthetic data
    original_content = '{"original": true}'

    output_file.write_text(
        original_content,
        encoding="utf-8",
    )

    # Attempt to overwrite the existing file
    with pytest.raises(FileExistsError):
        export_report({"new": "data"}, output_file)

    # Verify the original file remains unchanged
    assert output_file.read_text(encoding="utf-8") == original_content
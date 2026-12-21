import json

from pyops_lab.report import export_report


def test_export_report(tmp_path):
    # Synthetic test data
    data = {
        "total_logs": 4,
        "info": 1,
        "warnings": 1,
        "errors": 2,
        "status": "WARNING"
    }

    output_file = tmp_path / "report.json"

    export_report(data, output_file)

    assert output_file.exists()

    with output_file.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == data
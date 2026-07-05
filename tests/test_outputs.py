import json
from pathlib import Path


def test_report_exists():
    """Success Criterion 1: The report is written to /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json not found"


def test_report_contents():
    """Success Criterion 2: The report contains the expected summary values."""

    with open("/app/report.json", "r") as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"
import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_success_criterion_1_valid_json_report_exists():
    """Verifies instruction.md success criterion 1: create /app/report.json, and ensure it contains valid JSON."""
    assert REPORT.exists(), "missing /app/report.json"
    with REPORT.open() as f:
        json.load(f)


def test_success_criterion_2_exact_fields():
    """Verifies instruction.md success criterion 2: the JSON object contains exactly total_requests, unique_ips, and top_path."""
    with REPORT.open() as f:
        data = json.load(f)

    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_3_exact_values():
    """Verifies instruction.md success criterion 3: values exactly match the contents of /app/access.log."""
    with REPORT.open() as f:
        data = json.load(f)

    assert data == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }

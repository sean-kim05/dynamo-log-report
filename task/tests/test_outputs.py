import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    """Load the report the agent was asked to produce."""
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    report = json.loads(REPORT_PATH.read_text())
    assert isinstance(report, dict), "report.json must be a single JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines (6)."""
    assert _load_report()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the distinct client IP count (3)."""
    assert _load_report()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path."""
    assert _load_report()["top_path"] == "/index.html"

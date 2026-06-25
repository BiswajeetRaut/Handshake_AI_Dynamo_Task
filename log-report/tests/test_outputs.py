import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests is the integer count of all log lines."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == EXPECTED["total_requests"], (
        f"expected total_requests={EXPECTED['total_requests']}, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips is the integer count of distinct client IP addresses."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == EXPECTED["unique_ips"], (
        f"expected unique_ips={EXPECTED['unique_ips']}, got {data.get('unique_ips')}"
    )


def test_top_path():
    """Criterion 4: top_path is the URL path that appears most often across all requests."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == EXPECTED["top_path"], (
        f"expected top_path={EXPECTED['top_path']!r}, got {data.get('top_path')!r}"
    )
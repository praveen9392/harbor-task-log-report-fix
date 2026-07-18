import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_criterion_1_report_exists_and_valid_json():
    """Verifies success criterion 1: The report file must be saved to /app/report.json and must be a valid JSON object."""
    assert REPORT_PATH.exists(), "report.json does not exist"
    try:
        with open(REPORT_PATH) as f:
            data = json.load(f)
    except Exception as e:
        assert False, f"report.json is not valid JSON: {e}"
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_criterion_2_stats_correct():
    """Verifies success criterion 2: The JSON object must contain the correct total_requests and unique_ips."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "total_requests" in data, "total_requests key missing"
    assert "unique_ips" in data, "unique_ips key missing"
    assert data["total_requests"] == 6, f"Expected total_requests to be 6, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"Expected unique_ips to be 3, got {data['unique_ips']}"


def test_criterion_3_top_path_correct():
    """Verifies success criterion 3: The JSON object must contain the correct top_path."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "top_path" in data, "top_path key missing"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"

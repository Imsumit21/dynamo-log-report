import json
from pathlib import Path

OUTPUT = Path("/app/report.json")


def test_report_exists():
    """The agent must write /app/report.json."""
    assert OUTPUT.exists(), "report.json not found at /app/report.json"


def test_report_valid_json():
    """report.json must be valid JSON containing total_requests, unique_ips, and top_path."""
    data = json.loads(OUTPUT.read_text())
    assert "total_requests" in data, "missing key: total_requests"
    assert "unique_ips" in data, "missing key: unique_ips"
    assert "top_path" in data, "missing key: top_path"


def test_total_requests():
    """total_requests must equal 6 (the access log contains exactly 6 entries)."""
    data = json.loads(OUTPUT.read_text())
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"


def test_unique_ips():
    """unique_ips must equal 3 (clients: 192.168.0.1, 192.168.0.2, 10.0.0.5)."""
    data = json.loads(OUTPUT.read_text())
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"


def test_top_path():
    """top_path must be /index.html (appears 3 times, more than any other path)."""
    data = json.loads(OUTPUT.read_text())
    assert data["top_path"] == "/index.html", f"expected top_path='/index.html', got {data['top_path']}"

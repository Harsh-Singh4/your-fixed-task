import json
from pathlib import Path


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"

    with report.open() as f:
        return json.load(f)


def test_report_schema():
    """The report contains the required fields."""
    data = load_report()

    assert isinstance(data, dict)

    assert set(data.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """The total request count is correct."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips():
    """The unique IP count is correct."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path():
    """The most requested path is correct."""
    data = load_report()
    assert data["top_path"] == "/index.html"
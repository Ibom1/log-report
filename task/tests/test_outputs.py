import json
import re
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _expected():
    """Independently recompute the expected report from the log, using a
    different parsing approach than solution/solve.py so the two can't
    share the same bug."""
    total = 0
    ips = set()
    path_counts = {}
    for raw in LOG.read_text().splitlines():
        line = raw.strip()
        if not line:
            continue
        total += 1
        ip, _, _rest = line.partition(" ")
        ips.add(ip)
        quoted = re.search(r'"([^"]*)"', line)
        if quoted:
            parts = quoted.group(1).split(" ")
            if len(parts) >= 2:
                path_counts[parts[1]] = path_counts.get(parts[1], 0) + 1
    top_path = max(path_counts, key=path_counts.get) if path_counts else None
    return {"total_requests": total, "unique_ips": len(ips), "top_path": top_path}


def test_criterion_1_report_exists_and_valid_json():
    """instruction.md criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    json.loads(REPORT.read_text())


def test_criterion_2_total_requests_correct():
    """instruction.md criterion 2: total_requests equals the exact number
    of non-blank lines in /app/access.log."""
    data = json.loads(REPORT.read_text())
    expected = _expected()
    assert "total_requests" in data, "report.json missing 'total_requests'"
    assert data["total_requests"] == expected["total_requests"]


def test_criterion_3_unique_ips_correct():
    """instruction.md criterion 3: unique_ips equals the number of
    distinct client IP addresses (first field of each line)."""
    data = json.loads(REPORT.read_text())
    expected = _expected()
    assert "unique_ips" in data, "report.json missing 'unique_ips'"
    assert data["unique_ips"] == expected["unique_ips"]


def test_criterion_4_top_path_correct():
    """instruction.md criterion 4: top_path equals the request path that
    appears most often, with blank lines skipped and not counted."""
    data = json.loads(REPORT.read_text())
    expected = _expected()
    assert "top_path" in data, "report.json missing 'top_path'"
    assert data["top_path"] == expected["top_path"]

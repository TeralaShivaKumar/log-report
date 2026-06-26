import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _load():
    return json.loads(REPORT.read_text())


def _expected():
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT.exists(), "no report.json found"
    _load()  # raises json.JSONDecodeError if not valid JSON


def test_total_requests():
    """Criterion 2: total_requests equals the exact count of log entries."""
    assert _load()["total_requests"] == _expected()["total_requests"]


def test_unique_ips():
    """Criterion 3: unique_ips equals the exact count of distinct IP addresses."""
    assert _load()["unique_ips"] == _expected()["unique_ips"]


def test_top_path():
    """Criterion 4: top_path is the single most-requested URL path."""
    assert _load()["top_path"] == _expected()["top_path"]

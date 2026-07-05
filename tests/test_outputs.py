"""
tests/test_outputs.py

Each test below verifies exactly one success criterion from the corrected
instruction.md, which asks the agent to:
  (1) save findings to /app/report.json,
  (2) report the total number of requests,
  (3) report the number of unique clients (IPs), and
  (4) report which page was most popular (the top path).

Ground truth is computed independently here (not imported from solve.py)
so the verifier can't accidentally share a bug with the solution.
"""
import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    """Independently recompute the correct summary from access.log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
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


def test_findings_saved_to_report_json():
    """Criterion (1): findings are saved so they can be reviewed, at /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    json.loads(REPORT_PATH.read_text())


def test_total_requests_correct():
    """Criterion (2): the report states the correct total number of requests."""
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("total_requests") == _expected()["total_requests"], (
        f"total_requests={report.get('total_requests')!r}, "
        f"expected {_expected()['total_requests']}"
    )


def test_unique_clients_correct():
    """Criterion (3): the report states the correct number of unique clients (IPs)."""
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("unique_ips") == _expected()["unique_ips"], (
        f"unique_ips={report.get('unique_ips')!r}, "
        f"expected {_expected()['unique_ips']}"
    )


def test_top_path_correct():
    """Criterion (4): the report identifies the most popular page correctly."""
    report = json.loads(REPORT_PATH.read_text())
    assert report.get("top_path") == _expected()["top_path"], (
        f"top_path={report.get('top_path')!r}, "
        f"expected {_expected()['top_path']!r}"
    )

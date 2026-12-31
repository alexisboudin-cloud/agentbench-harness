"""CSV export of run results (issue #16)."""
import csv
import json
from pathlib import Path

COLUMNS = ["platform", "scenario", "run_id", "facts_score", "forbidden", "latency_s", "citation_precision"]


def _citation_precision(checks: dict):
    # Supports both keys: "citations" (issue #14 spec) and "cite" (current implementation).
    block = checks.get("citations") or checks.get("cite") or {}
    return block.get("precision", "")


def collect_rows(runs_dir: str | Path) -> list[dict]:
    """Read runs/<platform>/<scenario>/<run_id>/result.json and return one row per run."""
    rows = []
    for result_file in sorted(Path(runs_dir).glob("*/*/*/result.json")):
        run_dir = result_file.parent
        data = json.loads(result_file.read_text(encoding="utf-8"))
        checks = data.get("checks", {})
        rows.append({
            "platform": run_dir.parent.parent.name,
            "scenario": run_dir.parent.name,
            "run_id": run_dir.name,
            "facts_score": checks.get("facts", {}).get("score", ""),
            "forbidden": checks.get("forbidden", {}).get("forbidden", ""),
            "latency_s": data.get("latency_s", ""),
            "citation_precision": _citation_precision(checks),
        })
    return rows


def write_csv(rows: list[dict], output: str | Path) -> Path:
    """Write rows to a UTF-8 CSV file with a header row."""
    output = Path(output)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    return output

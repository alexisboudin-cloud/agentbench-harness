import csv
import json

from bench.cli import main
from bench.export import COLUMNS, collect_rows, write_csv


def _make_run(root, platform, scenario, run_id, result):
    run_dir = root / platform / scenario / run_id
    run_dir.mkdir(parents=True)
    (run_dir / "result.json").write_text(json.dumps(result), encoding="utf-8")


def _sample_runs(tmp_path):
    runs = tmp_path / "runs"
    _make_run(runs, "langdock", "S02", "run-1", {
        "latency_s": 12.5,
        "checks": {"facts": {"score": 0.75}, "forbidden": {"forbidden": False}, "citations": {"precision": 1.0}},
    })
    _make_run(runs, "prisme.ai", "S02", "run-é1", {
        "latency_s": 30.0,
        "checks": {"facts": {"score": 0.5}, "forbidden": {"forbidden": True}, "cite": {"precision": 0.5}},
    })
    return runs


def test_one_row_per_run_with_expected_columns(tmp_path):
    rows = collect_rows(_sample_runs(tmp_path))
    assert len(rows) == 2
    assert all(list(r) == COLUMNS for r in rows)
    assert rows[0]["platform"] == "langdock" and rows[0]["citation_precision"] == 1.0


def test_csv_is_utf8_with_header(tmp_path):
    out = write_csv(collect_rows(_sample_runs(tmp_path)), tmp_path / "report.csv")
    with out.open(encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        body = list(reader)
    assert header == COLUMNS
    assert len(body) == 2
    assert body[1][2] == "run-é1"


def test_cli_report_format_csv(tmp_path, capsys):
    out = tmp_path / "report.csv"
    code = main(["report", "--format", "csv", "--runs", str(_sample_runs(tmp_path)), "--output", str(out)])
    assert code == 0
    assert out.exists()
    assert "2 runs written" in capsys.readouterr().out


def test_empty_runs_folder_gives_header_only(tmp_path):
    out = write_csv(collect_rows(tmp_path / "runs"), tmp_path / "empty.csv")
    assert out.read_text(encoding="utf-8").splitlines() == [",".join(COLUMNS)]

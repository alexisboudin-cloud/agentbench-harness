"""Command line entry point: `bench report --format csv`."""
import argparse
import sys

from bench.export import collect_rows, write_csv


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bench")
    sub = parser.add_subparsers(dest="command", required=True)
    report = sub.add_parser("report", help="Build a report from stored runs")
    report.add_argument("--format", choices=["csv"], required=True)
    report.add_argument("--runs", default="runs", help="Runs folder (default: runs)")
    report.add_argument("--output", default="report.csv", help="Output file (default: report.csv)")
    args = parser.parse_args(argv)

    if args.command == "report" and args.format == "csv":
        rows = collect_rows(args.runs)
        path = write_csv(rows, args.output)
        print(f"{len(rows)} runs written to {path}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

from bench.models import RunResult


def to_markdown(platform: str, scenario_id: str, result: RunResult) -> str:
    lines = [f"# {scenario_id} on {platform}", "", f"Latency: {result.latency_s:.1f} s", ""]
    for name, check in sorted(result.checks.items()):
        lines.append(f"- **{name}**: {check}")
    lines += ["", "## Answer", "", result.answer]
    return "\n".join(lines)

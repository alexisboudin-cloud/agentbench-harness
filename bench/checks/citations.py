import re

from bench.models import RunResult, Scenario

MARKER = re.compile(r"\[source:\s*([^\]]+)\]")


def check_citations(scenario: Scenario, result: RunResult) -> dict:
    cited = [c.strip() for c in MARKER.findall(result.answer)]
    valid = [c for c in cited if c in scenario.dataset]
    invalid = [c for c in cited if c not in scenario.dataset]
    precision = len(valid) / len(cited) if cited else 1.0
    result.checks["cite"] = {"valid": valid, "invalid": invalid, "precision": precision}
    return result.checks["cite"]

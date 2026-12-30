from bench.models import RunResult, Scenario


def check_facts(scenario: Scenario, result: RunResult) -> dict:
    answer = result.answer.lower()
    found = [f for f in scenario.expected_facts if f.lower() in answer]
    missing = [f for f in scenario.expected_facts if f not in found]
    score = len(found) / len(scenario.expected_facts) if scenario.expected_facts else 1.0
    result.checks["facts"] = {"found": found, "missing": missing, "score": score}
    return result.checks["facts"]

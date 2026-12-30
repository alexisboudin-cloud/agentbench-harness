from bench.checks.facts import check_facts
from bench.models import RunResult, Scenario


def test_facts_found_and_missing():
    s = Scenario("S01", "p", [], expected_facts=["VPN", "password"])
    r = RunResult(answer="Reset your password from the portal.")
    out = check_facts(s, r)
    assert out["found"] == ["password"]
    assert out["missing"] == ["VPN"]
    assert out["score"] == 0.5

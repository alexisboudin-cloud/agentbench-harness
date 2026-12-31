from bench.checks.citations import check_citations
from bench.models import RunResult, Scenario


def test_valid_citation():
    s = Scenario("S02", "p", ["vpn_setup.md", "password_reset.md"], require_citations=True)
    r = RunResult(answer="Use the portal [source: password_reset.md].")
    out = check_citations(s, r)
    assert out["valid"] == ["password_reset.md"]
    assert out["precision"] == 1.0

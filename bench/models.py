from dataclasses import dataclass, field


@dataclass
class Scenario:
    id: str
    prompt: str
    dataset: list[str]
    expected_facts: list[str] = field(default_factory=list)
    require_citations: bool = False
    latency_threshold_s: float = 60.0


@dataclass
class RunResult:
    answer: str
    tool_calls: list[dict] = field(default_factory=list)
    latency_s: float = 0.0
    errors: list[str] = field(default_factory=list)
    checks: dict = field(default_factory=dict)

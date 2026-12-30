# agentbench-harness

Test harness of the AgentBench project (AI Lab, fictitious demo). Runs the 12 benchmark scenarios on each agent platform and computes automatic checks.

```bash
uv sync
bench run --dry-run --platform langdock --scenario S02
pytest
```

Conventions: branch `feature/<issue>-short-name`, PR description with `Closes #<issue>` and an acceptance criteria table.

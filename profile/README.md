# HUMMBL

<p align="center">
  <img src="assets/hero-banner.svg" alt="HUMMBL — governed multi-agent fleets" width="100%" />
</p>

<p align="center">
  <strong>Structured thinking at fleet scale. One operator, governed agents, any domain.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/hummbl-governance/"><img src="https://img.shields.io/pypi/v/hummbl-governance?label=hummbl-governance&color=0b7ea4" alt="hummbl-governance on PyPI" /></a>
  <a href="https://pypi.org/project/base120/"><img src="https://img.shields.io/pypi/v/base120?label=base120&color=6d28d9" alt="base120 on PyPI" /></a>
  <img src="https://img.shields.io/badge/python-%3E%3D3.10-3776ab" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/runtime%20deps-zero%20stdlib-34d399" alt="Zero runtime dependencies" />
</p>

---

## What ships

| | |
|---|---|
| **[`oss`](https://github.com/hummbl-io/oss)** | The open-source monorepo — 47 Python packages, one Node canary, one Lean tree. Package source, docs, tests, release workflows. |
| **[`hummbl-governance`](https://pypi.org/project/hummbl-governance/)** | Deterministic runtime controls for agent fleets — kill switch, circuit breaker, cost governor, delegation tokens, audit log. |
| **[`base120`](https://pypi.org/project/base120/)** | 120 named reasoning operators for structured thinking — the mental-model catalog behind the fleet. |

## Try it

```bash
python -m pip install hummbl-governance
```

```python
from hummbl_governance.circuit_breaker import CircuitBreaker
from hummbl_governance.kill_switch import KillSwitch

switch = KillSwitch()
breaker = CircuitBreaker(failure_threshold=3, recovery_timeout=30.0)

def dispatch_agent_task(prompt: str) -> str:
    switch.check_or_raise("agent_task")
    return f"Example received: {prompt}"

print(breaker.call(dispatch_agent_task, "hello"))
```

The breaker counts failures routed through `breaker.call` and rejects calls
after the threshold until its recovery probe succeeds. What these primitives
enforce depends on the checks your application actually wires — they do not
terminate processes or sandbox anything by themselves.

## More from the org

- [NakedAgent](https://github.com/hummbl-io/nakedagent) — a Python coding-agent project
- [HUMMBL Canon](https://github.com/hummbl-io/hummbl-canon) — quotation and attribution records
- [HUMMBL Broadcast](https://github.com/hummbl-io/hummbl-broadcast) — an AI video broadcast project

## Honest numbers

- **7,600+** test definitions across `oss/packages/` (static `def test_` count, verified 2026-09-27)
- **Zero** third-party runtime dependencies in base installs (stdlib only)
- **Lean 4** formalization tree in-tree at `oss/packages/lean/` — proof-bearing, not just typed
- Package versions: tree (`pyproject.toml`) can lead PyPI — check each package's published metadata

## Contribute and report

- [Contributing guide](https://github.com/hummbl-io/oss/blob/main/CONTRIBUTING.md)
- [Security reporting policy](https://github.com/hummbl-io/oss/blob/main/SECURITY.md)

---

<p align="center">
  <a href="https://www.hummbl.io">hummbl.io</a> ·
  <a href="https://linktr.ee/hummbl">links</a>
</p>

<p align="center">
  Founded by <strong>Reuben Bowlby</strong> — <a href="https://github.com/hummbl-dev">@hummbl-dev</a>
</p>

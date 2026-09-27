# HUMMBL

**Structured thinking at fleet scale. One operator, governed agents, any domain.**

HUMMBL develops open-source tools for structured reasoning and agent governance:
mental models, coordination protocols, and Python controls for application runtimes.

## Start here

- **[Open-source monorepo](https://github.com/hummbl-io/oss):** package source, documentation, tests, and release workflows.
- **[HUMMBL Governance](https://pypi.org/project/hummbl-governance/):** Python primitives including circuit breakers, kill switches, cost governors, and delegation tokens.
- **[Base120](https://pypi.org/project/base120/):** mental models and tools for structured reasoning.
- **[Website](https://www.hummbl.io):** HUMMBL's work and services.

Use each package's published metadata for its current version, Python requirements,
and dependencies. Repository main can contain changes that are not yet released.

## More public projects

- [NakedAgent](https://github.com/hummbl-io/nakedagent): a Python coding-agent project.
- [HUMMBL Canon](https://github.com/hummbl-io/hummbl-canon): quotation and attribution records.
- [HUMMBL Broadcast](https://github.com/hummbl-io/hummbl-broadcast): an AI video broadcast project.

## Try a circuit breaker

This example was checked against the published `hummbl-governance==1.4.2` wheel.
The version pin makes the example reproducible; it is not a claim that this will
remain the latest release.

```bash
python -m pip install hummbl-governance==1.4.2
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

The breaker counts failures from calls routed through `breaker.call`. After the
threshold it rejects calls until its recovery probe is allowed. The stop check
applies to the task type passed to `check_or_raise` and the switch's configured
mode. Here the switch starts disengaged and the task only returns a string.
Connecting an operator control, persisting state, and routing actual work through
these checks are application integration tasks. These Python objects do not
terminate processes or enforce an operating-system sandbox by themselves.

## Security and release evidence

The governance package's base installation has no third-party runtime dependencies;
optional extras can add dependencies. Reducing runtime dependencies reduces one
source of exposure; Python, build tooling, application
code, credentials, and deployment configuration still need their own controls.

For a particular release, inspect its package metadata, source revision, tests,
and any attached provenance or attestations. A configured release workflow does
not establish that every historical artifact has the same evidence. Test counts
and supported environments belong to the specific revision or release they describe.

HUMMBL's primitives can be integrated into an orchestrator or custom application.
The protection they provide depends on the checks the application actually
enforces and the authority behind its keys, policies, and state.

## Contribute and report issues

- [Open-source contributing guide](https://github.com/hummbl-io/oss/blob/main/CONTRIBUTING.md)
- [Open-source security reporting policy](https://github.com/hummbl-io/oss/blob/main/SECURITY.md)

## Connect

[hummbl.io](https://www.hummbl.io) · [GitHub](https://github.com/hummbl-io) · [Links](https://linktr.ee/hummbl)

Founded by **Reuben Bowlby** — [@hummbl-dev](https://github.com/hummbl-dev).

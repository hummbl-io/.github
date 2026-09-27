# HUMMBL

**Structured thinking at fleet scale. One operator, governed agents, any domain.**

HUMMBL is open-source infrastructure for governed agent fleets: a coordination bus, governance primitives (kill switches, circuit breakers, delegation tokens, verifiable receipts), executable mental models (Base120), and a cognition layer that runs inside your Python environment.

`51 Implemented Primitives` | `14 Kernel Invariants` | `7 Doctrine Invariants` | `3,500+ Tests` | `0 Runtime Dependencies` | `Python 3.11–3.14` | `GitHub Enterprise`

---

## Canonical Open-Source Monorepo

All canonical HUMMBL open-source Python packages are maintained and released from a single public monorepo:

### **[hummbl-io/oss](https://github.com/hummbl-io/oss)**

| Package | Status | PyPI | Description |
| :--- | :--- | :--- | :--- |
| **`hummbl-governance`** | **Live 1.4.2** *(1.5.0 in tree)* | [![PyPI](https://img.shields.io/pypi/v/hummbl-governance)](https://pypi.org/project/hummbl-governance/) | Deterministic runtime safety primitives: kill switches (4 modes), circuit breakers, cost governors, HMAC delegation tokens. 3,500+ tests, stdlib-only. |
| **`base120`** | **Live 3.0.3** | [![PyPI](https://img.shields.io/pypi/v/base120)](https://pypi.org/project/base120/) | 120 validated mental models across 6 transformation families (Perspective, Inversion, Composition, Decomposition, Recursion, Systems) with operator algebra CLI. |
| **`hummbl-bus`** | **Live 0.2.0** | [![PyPI](https://img.shields.io/pypi/v/hummbl-bus)](https://pypi.org/project/hummbl-bus/) | Secure, append-only TSV multi-agent coordination bus protocol. |
| **`hummbl-cognition`** | **Live 0.1.0** | [![PyPI](https://img.shields.io/pypi/v/hummbl-cognition)](https://pypi.org/project/hummbl-cognition/) | Cognitive Ledger Protocol (CLP) and Open Brain server for shared agent memory and provenance. |
| **`hummbl-tuples`** | **Live 0.2.2** | [![PyPI](https://img.shields.io/pypi/v/hummbl-tuples)](https://pypi.org/project/hummbl-tuples/) | Typed Tuples governance model. |
| **`hummbl-bif`** | **Live 1.0.1** | [![PyPI](https://img.shields.io/pypi/v/hummbl-bif)](https://pypi.org/project/hummbl-bif/) | Batch Ingestion Framework for systematic technical knowledge acquisition. |
| **`governed-compression`** | **Live 0.1.0** | [![PyPI](https://img.shields.io/pypi/v/governed-compression)](https://pypi.org/project/governed-compression/) | Governed vector and KV-cache compression research with reproducible benchmarks. |

---

## Public Repositories

In addition to the central monorepo, HUMMBL maintains dedicated public repositories for focused open-source tooling and datasets:

| Repository | Purpose | Visibility |
| :--- | :--- | :--- |
| **[hummbl-io/oss](https://github.com/hummbl-io/oss)** | Primary public monorepo: 47 in-tree Python packages, release pipeline, build locks, and documentation. | Public |
| **[hummbl-io/nakedagent](https://github.com/hummbl-io/nakedagent)** | Autonomous coding agent with **zero third-party runtime dependencies**. Ollama-backed, stdlib-only Python. | Public |
| **[hummbl-io/hummbl-canon](https://github.com/hummbl-io/hummbl-canon)** | Provenance-first corpus of quotable lines — claimed vs verified attribution, receipts, and personal resonance. | Public |
| **[hummbl-io/hummbl-broadcast](https://github.com/hummbl-io/hummbl-broadcast)** | Continuous AI-generated video broadcast pipeline. | Public |
| **[hummbl-io/.github](https://github.com/hummbl-io/.github)** | Organization defaults, incident response framework, PR & issue governance templates. | Org Defaults |

---

## Quickstart

Install the canonical foundations directly from PyPI:

```bash
# Executable mental models for structured reasoning
pip install base120

# Deterministic safety primitives (stdlib-only, zero dependencies)
pip install hummbl-governance

# Multi-agent coordination bus and cognitive ledger
pip install hummbl-bus hummbl-cognition
```

### Deterministic Safety in 4 Lines of Python

HUMMBL primitives run entirely on the Python standard library. No bloated dependency trees, no network calls to external policy engines:

```python
from hummbl_governance.kill_switch import KillSwitch
from hummbl_governance.circuit_breaker import CircuitBreaker

# Instant, deterministic kill switch with local state check
kill_switch = KillSwitch()
assert not kill_switch.is_engaged(), "Fleet operations halted by operator"

# Automatic circuit breaker: trips open after 3 failures, resets after cooldown
breaker = CircuitBreaker(threshold=3, timeout=30.0)

@breaker.protect
def dispatch_agent_task(prompt: str) -> str:
    # Your agent runtime logic here
    return "completed"
```

---

## Enterprise Posture & Security

HUMMBL is engineered for single operators and enterprise teams running sovereign fleets of autonomous AI agents. We operate on **GitHub Enterprise** with uncompromising supply-chain and governance standards:

1. **Zero External Runtime Dependencies**: Core governance primitives and Base120 have 0 third-party runtime dependencies. They cannot be compromised by upstream dependency hijacking or breaking sub-dependency releases.
2. **Hash-Locked Build Environments**: Every published wheel is built in an isolated environment where all build tools, backends, and test extras are pinned by SHA-256 hashes in `requirements-build.lock` and installed via `pip --require-hashes`.
3. **Cryptographic Provenance & Attestation**: Releases use PyPI Trusted Publishing (OIDC, zero long-lived credentials), are signed with Sigstore, include GitHub build-provenance attestations, and bundle CycloneDX Software Bills of Materials (SBOMs).
4. **Deterministic Controls Over Probabilistic Guardrails**: Prompt filters and LLM self-evaluations are non-deterministic. HUMMBL enforces mathematical and operational guarantees: HMAC-SHA256 signed delegation tokens, hard resource budgets, 4-mode kill switches (process, network, agent, fleet), and verifiable state transition receipts.
5. **Rigorous Test Coverage**: Over 3,500 automated tests enforce kernel invariants (K1–K14) and doctrine invariants (D1–D7) across Python 3.11 through 3.14.

---

## How HUMMBL Compares

| Dimension | Orchestration Frameworks *(LangChain, CrewAI, AutoGen)* | HUMMBL |
| :--- | :--- | :--- |
| **Primary Question** | *"How do I chain prompts and route messages between agents?"* | *"What is an agent mathematically and contractually allowed to do?"* |
| **Safety Mechanism** | Probabilistic prompt filters and model self-policing | Deterministic invariants, signed tokens, kill switches, and circuit breakers |
| **Dependencies** | Dozens to hundreds of third-party packages | **Zero runtime dependencies** (Python standard library only) |
| **Auditability** | Ephemeral console logs or vendor dashboard exports | Cryptographically verified, append-only coordination logs and state receipts |
| **Lock-in** | Tightly coupled to specific runtime abstractions | Composable primitives that sit under **any** orchestrator or custom loop |

---

## Incident Response & Contributing

- **Security Policy:** See [`SECURITY.md`](https://github.com/hummbl-io/.github/blob/main/SECURITY.md) for vulnerability disclosure procedures.
- **Incident Response:** Read the organization-wide [Incident Response Playbook](https://github.com/hummbl-io/.github/blob/main/docs/incident-response.md) covering Sev0–Sev3 escalation, 48-hour postmortem requirements, and on-call practices.
- **Contributing:** Review [CONTRIBUTING.md](https://github.com/hummbl-io/.github/blob/main/CONTRIBUTING.md) for commit standards, agent verification gates, and receipt requirements.

---

## Connect

- **Website:** [hummbl.io](https://www.hummbl.io)
- **Founder & Principal Architect:** Reuben Bowlby ([@hummbl-dev](https://github.com/hummbl-dev) · [@ReubenBowlby](https://x.com/ReubenBowlby))
- **PyPI Organization:** [pypi.org/user/hummbl](https://pypi.org/user/hummbl/)
- **Social / Links:** [linktr.ee/hummbl](https://linktr.ee/hummbl)

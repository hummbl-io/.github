# HUMMBL Developer Showcase (`hummbl-dev`)

<div align="center">

[![Validation Tests](https://img.shields.io/badge/Validation%20Tests-15%2C600%2B-blue?style=for-the-badge)](https://github.com/hummbl-io/oss)
[![Mental Models](https://img.shields.io/badge/Base120-120%20Models-purple?style=for-the-badge)](https://github.com/hummbl-io/oss)
[![Runtime Dependencies](https://img.shields.io/badge/Runtime%20Deps-Zero%20(stdlib)-brightgreen?style=for-the-badge)](https://github.com/hummbl-io/oss)
[![Formal Verification](https://img.shields.io/badge/Formal%20Verification-Lean%204%20(0%20sorry)-orange?style=for-the-badge)](https://github.com/hummbl-io/hummbl-formalization)
[![PyPI](https://img.shields.io/pypi/v/hummbl-governance?style=for-the-badge)](https://pypi.org/project/hummbl-governance/)
[![License](https://img.shields.io/badge/License-Apache%202.0%20%7C%20MIT-blue?style=for-the-badge)](https://github.com/hummbl-io/oss/blob/main/LICENSE)

**Deterministic Safety Controls, Mental Model Reasoning & Formal Verification for Autonomous Multi-Agent AI Systems.**

[Quickstart](#quickstart) • [Showcase Ecosystem](#showcase-ecosystem) • [Architecture](#architecture) • [Canonical Metrics](#canonical-metrics) • [Enterprise Forge](#hummbl-io-enterprise-forge)

</div>

---

## Overview

**HUMMBL** is an open-source governance framework and reasoning substrate for multi-agent AI fleets. While orchestration frameworks (LangChain, CrewAI, AutoGen) focus on chaining prompts together, **HUMMBL answers what an autonomous agent is allowed to do** — providing deterministic runtime safety, auditability, and cognitive bounds with **zero third-party runtime dependencies**.

All runtime primitives use Python stdlib only (hashlib, hmac, sqlite3, dataclasses) — eliminating dependency supply chain risks in high-assurance environments.

---

## Quickstart

Install the core runtime governance primitives directly from PyPI:

```bash
pip install hummbl-governance
```

```python
from hummbl_governance.primitives import KillSwitch, CircuitBreaker, DelegationToken

# 1. Initialize 4-Stage Kill Switch (NORMAL -> SHADOW -> RESTRICTED -> ENGAGED)
kill_switch = KillSwitch()

# 2. Issue HMAC-SHA256 Signed Delegation Token
token = DelegationToken.issue(
    issuer="supervisor-agent",
    delegate="researcher-agent",
    scope="read:preprints",
    ttl_seconds=3600
)

# 3. Guard Execution with Circuit Breaker
with CircuitBreaker("external_api_adapter", failure_threshold=3, recovery_timeout=60):
    # Agent action executes with deterministic safety
    pass
```

---

## Showcase Ecosystem

| Repository / Module | Description | Category | Status |
|---|---|---|---|
| **[`hummbl-governance`](https://github.com/hummbl-io/oss/tree/main/packages/python/hummbl-governance)** | 25 runtime safety primitives (Kill Switch, Circuit Breakers, HMAC Delegation, Cost Governor, Audit Bus). | Runtime Safety | [![PyPI](https://img.shields.io/pypi/v/hummbl-governance)](https://pypi.org/project/hummbl-governance/) |
| **[`base120`](https://github.com/hummbl-io/oss/tree/main/packages/python/base120)** | 120 operational mental models organized into 6 domains for structured agent reasoning. | Cognitive Core | [![License](https://img.shields.io/badge/License-Apache%202.0-blue)](https://github.com/hummbl-io/oss) |
| **[`hummbl-formalization`](https://github.com/hummbl-io/hummbl-formalization)** | Lean 4 mathematical proof kernel verifying bounds on agent persistence and goal-directedness (`0 sorry`). | Formal Verification | [![Lean 4](https://img.shields.io/badge/Lean-4.34.0-orange)](https://github.com/hummbl-io/hummbl-formalization) |
| **[`mcp-server`](https://github.com/hummbl-io/oss)** | Model Context Protocol (MCP) server exposing Base120 frameworks and governance tools to Claude Desktop & Cursor. | Tool Integration | [![MCP](https://img.shields.io/badge/Protocol-MCP-green)](https://github.com/hummbl-io/oss) |
| **[`hummbl-taxonomy`](https://github.com/hummbl-io/oss/tree/main/packages/python/hummbl-taxonomy)** | Governed intelligence tier classifier and taxonomy engine for automated capability scoring. | Classification | [![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)](https://github.com/hummbl-io/oss) |
| **[`hummbl-compass`](https://github.com/hummbl-io/oss/tree/main/packages/python/hummbl-compass)** | Multi-agent directional navigation, spatial vector routing, and topology coordination. | Multi-Agent | [![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen)](https://github.com/hummbl-io/oss) |
| **[`hummbl-validation`](https://github.com/hummbl-io/oss/tree/main/packages/python/hummbl-validation)** | Invariant and schema validation primitives for sterile execution pipelines. | Invariant Engine | [![Tests](https://img.shields.io/badge/Tests-26%2F26-brightgreen)](https://github.com/hummbl-io/oss) |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       HUMMBL MULTI-AGENT RUNTIME                            │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  [1. COGNITIVE ADMISSION]                                                   │
│   └── Task Intent & Invariant Schema Check                                  │
│                                                                             │
│  [2. REASONING & FORMAL BOUNDS]                                             │
│   ├── Base120 Mental Models (120 Operator Frameworks via MCP)               │
│   └── Lean 4 Mathematical Proof Kernel (Ashby-Wissner-Gross Bounds)         │
│                                                                             │
│  [3. DETERMINISTIC EXECUTION CONTROLS]                                      │
│   ├── HMAC-SHA256 Signed Delegation Tokens (Scoped TTL)                     │
│   ├── Dynamic Cost Governor & Token Budget Watchdog                         │
│   └── Circuit-Breaker Wrapped External Adapters                             │
│                                                                             │
│  [4. OBSERVABILITY & SAFETY ENFORCEMENT]                                    │
│   ├── Append-Only Audit Bus (Cryptographically Hashed TSV / JSONL)          │
│   └── 4-Stage Kill Switch (NORMAL -> SHADOW -> RESTRICTED -> ENGAGED)       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Canonical Metrics

Per the **HUMMBL Public Verification Standard**:

* **15,600+ Aggregate Validation Tests**: Across all public open-source libraries, formalization proofs, and private founder-operator substrates.
* **1,031 Repo-Local Tests**: Visible in the core `hummbl-governance` PyPI package.
* **25 Runtime Primitives**: Zero external dependencies, pure Python standard library.
* **0 Sorry Proofs**: 100% verified Lean 4 kernel theorems (`AshbyWissnerGross.lean` and `Basic.lean`).
* **5+ Concurrent Autonomous Agents**: Coordinated in daily operational production.

---

## `hummbl-io` Enterprise Forge

The **`hummbl-dev`** organization represents our public developer showcase, open-source toolkits, and interactive playgrounds.

For enterprise repositories, client delivery systems, and production agent substrates, visit **[`github.com/hummbl-io`](https://github.com/hummbl-io)**.

---

## Maintainer & Founder

Built by **[Reuben Bowlby](https://reubenbowlby.com)** — AI Systems Engineer & Principal Architect.

* **Website**: [reubenbowlby.com](https://reubenbowlby.com)
* **LinkedIn**: [linkedin.com/in/reubenbowlby](https://www.linkedin.com/in/reubenbowlby/)
* **Email**: `reuben@hummbl.io`
* **Open Source Monorepo**: [`hummbl-io/oss`](https://github.com/hummbl-io/oss)

---

<div align="center">
  <sub>Dual-licensed under Apache 2.0 and MIT. Governed under the HUMMBL Constitution.</sub>
</div>

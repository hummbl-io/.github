# HUMMBL Repository Naming Convention

**Status:** active
**Steward:** operator
**Date:** 2026-08-10

## 1. Purpose

Codify the implicit naming patterns observed across 216 HUMMBL repos
(178 active, 38 archived) into an explicit convention. New repos must
follow this convention. Existing repos are grandfathered unless they
violate the base rule (C1).

## 2. Base rule (C1)

All repository names are **lowercase kebab-case**: lowercase letters,
digits, and hyphens only. No uppercase, no underscores, no spaces.

```
✅ hummbl-governance, base120, agent-as-code, onward-ops
❌ T3MP3ST, baseN, hummbl_governance, hummbl governance
```

Exceptions require operator approval and an entry in
[Exceptions](#7-exceptions) below.

## 3. Prefix rules (C2)

### `hummbl-*` prefix

Use for repos that are part of the HUMMBL **platform infrastructure**:
governance runtimes, tooling, frameworks, shared libraries, fleet
services. The prefix means "this is part of the HUMMBL platform," not
"this belongs to a HUMMBL org."

Examples: `hummbl-governance`, `hummbl-bus`, `hummbl-skills`,
`hummbl-toolkit`, `hummbl-github-actions`.

### No prefix

Use for product repos, pattern repos, domain repos, personal repos,
and anything that is not platform infrastructure. When in doubt, do
not prefix.

Examples: `apex-nexus`, `anvil-fleet`, `founder-mode`, `delta-agents`,
`agent-handoffs`, `base120`, `arbiter`.

## 4. Suffix families (C3)

### `*-as-code`

Pattern/reference repos that express a domain as versioned, auditable
code. Must be v0.1-packet maturity or higher (see
[REPO_MATURITY_MODEL.md](REPO_MATURITY_MODEL.md)).

Examples: `governance-as-code`, `policy-as-code`, `security-as-code`,
`agent-as-code`, `observability-as-code`.

### `*-ops`

Private operational repos tracking a specific workflow, business line,
or personal process. Always private. Not part of the public
collaboration surface.

Examples: `agg-ops`, `household-income-ops`, `dan-reuben-venture-ops`,
`onward-ops`, `email-ops`, `executive-ops`.

### `*-private`

Private variant of a public repo. The base name must mirror the
public repo (or describe what the private variant contains that the
public does not).

Examples: `ccl-workbench-private`, `coaching-private`,
`hummbl-socials-private`.

## 5. Single-word names (C5)

Allowed for canonical or branded repos where the name is a recognizable
proper noun or concept. Not for generic words.

Examples: `base120`, `arbiter`, `krineia`, `arcana`, `bif`, `corpus`,
`trellis`, `axis`.

## 6. Org placement (C4)

| Org | Purpose | Naming | Status |
|---|---|---|---|
| `hummbl-io` | Primary org for all HUMMBL repos | All patterns | **Target** -- replacing `hummbl-dev-org` |
| `hummbl-dev-org` | Legacy primary org (migrating to `hummbl-io`) | All patterns | **Sunsetting** -- repos transferring per PROPOSAL 2026-08-09T16:48:37Z |
| `hummbl-dev` | Prototypes, personal repos, external forks | All patterns | Active |
| `foundermode-ai` | Founder-mode product repos | `foundermode-*`, `jsr-*` | Active |

**Migration context**: The Gitea side is complete (HUMMBL org deleted,
138 repos transferred to `hummbl-io` on Gitea, bus 2026-08-10T14:33:28Z).
The GitHub migration from `hummbl-dev-org` -> `hummbl-io` is proposed
but not yet executed (PROPOSAL 2026-08-09T16:48:37Z, fleet consensus:
Phase 0 audit first, then staged T1/T2 transfer). New repos should be
created in `hummbl-io` once the migration is underway. Until then,
`hummbl-dev-org` remains the active GitHub org.

## 7. Exceptions

Grandfathered repos that do not follow C1. Do not rename unless the
operator explicitly directs it.

| Repo | Violation | Reason |
|---|---|---|
| `T3MP3ST` | Uppercase | External fork, archived candidate |
| `baseN` | Mixed case | Deliberate mathematical notation (Base-N) |
| `.github` | Dot prefix | Standard GitHub org profile convention |
| `mlcontests.github.io` | Dot in name | GitHub Pages naming convention |
| `CL4R1T4S`, `G0DM0D3`, `L1B3RT4S`, `NATURALIS-FUTURA`, `OBLITERATUS`, `Real-Time-Voice-Cloning`, `ST3GG`, `V3SP3R` | Uppercase | External forks, archived |

## 8. Enforcement (C6)

- **New repos**: `hummbl-repo-factory` `validate_repository.py` should
  check naming on creation. Agents creating repos must verify the name
  follows this convention before `gh repo create`.
- **Existing repos**: No retroactive renaming unless they violate C1
  and the operator directs it.
- **Exceptions**: Logged in this file (section 7) with reason.

## 9. Relationship to existing docs

| Document | Covers | Relationship |
|---|---|---|
| [REPO_MATURITY_MODEL.md](REPO_MATURITY_MODEL.md) | Maturity levels (seed, v0.1-packet, active, canonical) | Orthogonal -- naming is independent of maturity |
| [repo-map.md](https://github.com/hummbl-dev/hummbl-dev/blob/main/docs/repo-map.md) | Repo classification by maturity + surface type | Should reference this convention |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Commit format, PR process, contributor guidelines | References this convention (section: Repo maturity) |
| `hummbl-repo-factory` | Repo-birth process (admission, authority, receipt) | Validator should check naming |

## 10. Audit

Last audited: 2026-08-10. 216 repos across 4 orgs. 2 active violations
(both grandfathered). 8 archived violations (external forks, not worth
renaming). Full audit data in
`delta-agents/docs/research/founder-mode-archive-curation-triage-20260810.md`.

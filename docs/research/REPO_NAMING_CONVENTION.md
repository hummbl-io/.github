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

`hummbl-io` is the active primary GitHub org. New repositories are created there. The estate stays in this one org.

| Org | Purpose | Naming | Status |
|---|---|---|---|
| `hummbl-io` | Primary org for HUMMBL repos | All patterns | **Active** |
| `hummbl-io-org` | Historical name recovered from the 2026-08-10 org-profile copy of this table | -- | **Historical.** `GET /orgs/hummbl-io-org` returned 404 on 2026-10-31. The same-day user lookup also returned 404. This name is not the active org. |
| `foundermode-ai` | Named in the 2026-08-10 table for founder-mode product repos | `foundermode-*`, `jsr-*` | **Unreadable here.** `GET /orgs/foundermode-ai` returned 404 for this token on 2026-10-31. `GET /users/foundermode-ai` returned an organization record (id 269995771). New HUMMBL repos stay in `hummbl-io`. |

The third row of the 2026-08-10 table ("Prototypes, personal repos, external forks") already read `hummbl-io` in both the org-profile copy and this file, so that row's earlier org name is not recoverable from either copy. It is not restored here.

Gitea transfer receipt, kept as history: bus 2026-08-10T14:33:28Z recorded 138 repos transferred to `hummbl-io` on Gitea. That receipt is not a second GitHub org.

## 7. Exceptions

Names that stay outside lowercase kebab-case, with a recorded reason. Anything still undecided is pending. Pending names are not exceptions.

| Repo | Violation | Reason |
|---|---|---|
| `baseN` | Mixed case | Approved notation (Base-N) |
| `.github` | Dot prefix | GitHub requires this repository name |

### Detached upstream copies

These names are not casing exceptions. They are standalone copies. None of them is a GitHub fork object. Pliny-inspired work belongs in `pliny-lab`. Contributions go to the upstream repositories. Archive-or-delete of each copy is still an owner decision. An in-repo note on `NATURALIS-FUTURA` says clone-only; the owner direction is to contribute upstream. That tension is unresolved, so this pass does not open an upstream pull request.

| Repo | Upstream | Recorded 2026-10-31 |
|---|---|---|
| `T3MP3ST` | `elder-plinius/T3MP3ST` | Pliny's repository. The copy's default branch is `fix/devin/tech-debt-cleanup`. |
| `CL4R1T4S` | `elder-plinius/CL4R1T4S` | Detached copy |
| `G0DM0D3` | `elder-plinius/G0DM0D3` | Detached copy |
| `L1B3RT4S` | `elder-plinius/L1B3RT4S` | Detached copy |
| `NATURALIS-FUTURA` | `elder-plinius/NATURALIS-FUTURA` | Detached copy |
| `OBLITERATUS` | `elder-plinius/OBLITERATUS` | Detached copy |
| `ST3GG` | `elder-plinius/ST3GG` | Detached copy |
| `v3sp3r` | `elder-plinius/v3sp3r` | Live repository name is lowercase `v3sp3r`. The old table spelled it `V3SP3R`. |
| `AI-Scientist-v2` | SakanaAI `AI-Scientist-v2` | Detached copy |
| `MonitoRing` | `bennjordan/MonitoRing` (MIT) | Detached copy |

### Checked absent

`mlcontests.github.io` and `Real-Time-Voice-Cloning` are not repositories in `hummbl-io` (`GET` 404, and org search returned no match, 2026-10-31). They are not current exceptions.

### Pending

The owner has not decided which of these stay as exceptions: `.github-dev`, `.repo-template`, `BETS`, `CAAR`, `reubenbowlby.com`.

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
| [repo-map.md](https://github.com/hummbl-io/hummbl-io/blob/main/docs/repo-map.md) | Repo classification by maturity + surface type | Should reference this convention |
| [CONTRIBUTING.md](../../CONTRIBUTING.md) | Commit format, PR process, contributor guidelines | References this convention (section: Repo maturity) |
| `hummbl-repo-factory` | Repo-birth process (admission, authority, receipt) | Validator should check naming |

## 10. Audit

Last audited: 2026-08-10. 216 repos across 4 orgs. 2 active violations
(both grandfathered). 8 archived violations (external forks, not worth
renaming). This paragraph is the 2026-08-10 snapshot. Section 6 and
section 7 were corrected on 2026-10-31 and are the current reading.
Full audit data in
`delta-agents/docs/research/founder-mode-archive-curation-triage-20260810.md`.

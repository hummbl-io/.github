# CONSTITUTION.md — <repo>

> **This is a starter template from `hummbl-io/.github/governance/templates/`. Do not copy verbatim. Replace every `<repo>`, `<...>` placeholder, and `REPO-SPECIFIC:` marker with locally specific content. Delete this banner.**
>
> Canonical standard: `hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md` (internal repo — fleet members only)

**Status:** draft v0.1
**Steward:** <steward>
**Approving human:** Reuben Bowlby
**Source of record:** git

## 1. Identity

`hummbl-io/<repo>` — <one-sentence identity>.

## 2. Scope

In scope: <REPO-SPECIFIC: what this repo governs>.

Out of scope: <REPO-SPECIFIC: what this repo does not govern>.

## 3. Higher authority

This repo constitution operates under the higher-authority operating-environment constitution (<REPO-SPECIFIC: path on the host, e.g. `C:\_governance\OPERATING_ENVIRONMENT_CONSTITUTION.md`>) and the HUMMBL Repo Standard (`hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md`) (internal repo — fleet members only). This constitution may be stricter than both, never weaker.

## 4. Protected invariants

<REPO-SPECIFIC: list the invariants that cannot change without a constitutional amendment + receipt + human approval. Examples:>

- <Invariant 1>
- <Invariant 2>

## 5. Authority

- **Steward:** <steward>
- **Approving human:** Reuben Bowlby
- **Codeowners:** `CODEOWNERS`
- **Agent operating contract:** `AGENTS.md`

## 6. Receipt-triggering changes

The following changes require a KRINEIA receipt before admission:

- <REPO-SPECIFIC: e.g. canonical doc edits, schema changes, agent handoffs, authority changes, release tags>

## 7. Human approval requirements

<REPO-SPECIFIC: which decisions require explicit human approval versus which are delegated to deterministic gates or bounded agent authority.>

## 8. Amendment

Changes to this constitution require: a PR, an ADR under `docs/adr/`, a KRINEIA receipt, and human approval (Reuben Bowlby). Breaking changes bump this constitution's version (SemVer).

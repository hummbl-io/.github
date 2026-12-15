# HUMMBL_FORK.md — <repo>

> **This is a starter template from `hummbl-io/.github/governance/templates/`. Do not copy verbatim. Replace every `<repo>`, `<...>` placeholder. Delete this banner.**
>
> Canonical standard: `hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md` (internal repo — fleet members only) §5.4

## Fork boundary

This repo is an upstream fork/import. Preserve upstream semantics unless explicitly creating a HUMMBL patch. Do not confuse upstream authority with HUMMBL authority. HUMMBL governance applies only to HUMMBL-authored additions.

## Upstream

- **Source:** <REPO-SPECIFIC: upstream repo URL>
- **Upstream license:** <REPO-SPECIFIC>
- **Fork purpose:** <REPO-SPECIFIC: why this fork exists — tracking, patch, experiment, archive>

## HUMMBL patches

<REPO-SPECIFIC: list HUMMBL-authored additions or patches, if any. If none, state "No HUMMBL patches. Fork is tracking-only.">

## Governance

- `AGENTS.md` — HUMMBL-local agent operating contract (applies to HUMMBL-authored additions only)
- `KRINEIA.md` — HUMMBL-local receipt manifest (applies to HUMMBL-authored additions only)
- `hummbl.repo.yaml` — manifest declaring `status: "fork"`, `purpose.type: "fork"`

Upstream files (`README.md`, `LICENSE`, `CONTRIBUTING.md`, etc.) are **not** HUMMBL governance and must not be edited unless creating an explicit patch documented above.

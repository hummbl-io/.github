# HUMMBL Repo Standard — Templates

Starter templates for the HUMMBL Repo Standard v0.1.

- **Canonical standard:** `hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md` (internal repo — fleet members only)
- **Manifest schema:** `hummbl-io/hummbl-governance/schemas/hummbl-repo-manifest.schema.json` (internal repo — fleet members only)

## What's here

| Template | Purpose |
|----------|---------|
| `CONSTITUTION.md` | binding repo law: authority, scope, protected invariants, amendment |
| `DOCTRINE.md` | interpretive framework: thesis, vocabulary, principles, boundaries |
| `AGENTS.md` | agent operating contract: read order, allowed/risky/forbidden work, validation, receipts |
| `KRINEIA.md` | repo-local receipt/governance manifest (not the receipt schema) |
| `hummbl.repo.yaml` | machine-readable registry atom |
| `HUMMBL_FORK.md` | fork-boundary file for upstream forks/imports |

## How to use

1. **Do not copy verbatim.** Every template has `<repo>`, `<...>` placeholders and `REPO-SPECIFIC:` markers. Replace them with locally specific content.
2. **Delete the banner** at the top of each template once localized.
3. **Validate** the resulting `hummbl.repo.yaml` against the manifest schema.
4. **Repo constitutions may be stricter than the standard, never weaker.**

## Provider neutrality

Root governance (`CONSTITUTION.md`, `AGENTS.md`, `KRINEIA.md`, `DOCTRINE.md`, `hummbl.repo.yaml`) must be model/provider/vendor neutral. No provider name may appear as a precondition of authority. Provider-specific guidance lives in adapter docs under `docs/` or `.hummbl/` in the consuming repo.

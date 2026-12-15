# AGENTS.md — <repo>

> **This is a starter template from `hummbl-io/.github/governance/templates/`. Do not copy verbatim. Replace every `<repo>`, `<...>` placeholder, and `REPO-SPECIFIC:` marker with locally specific content. Delete this banner.**
>
> Canonical standard: `hummbl-io/hummbl-governance/docs/standards/HUMMBL_REPO_STANDARD.md` (internal repo — fleet members only)
>
> Root governance must be model/provider/vendor neutral. No provider name (Claude, Codex, Devin, Gemini, Cursor, OpenAI, Anthropic, Cognition, Copilot, etc.) may appear as a precondition of authority in this file. Provider-specific guidance lives in adapter docs under `docs/` or `.hummbl/`.

## Project

**<repo>** — <one-sentence identity>.

## Scope

- In scope: <REPO-SPECIFIC>
- Out of scope: <REPO-SPECIFIC>

## Required read order

1. `README.md`
2. `CONSTITUTION.md`
3. `KRINEIA.md`
4. <REPO-SPECIFIC: normative docs, e.g. `INVARIANTS.md`, `RECEIPT_SCHEMA.md`>
5. `AGENTS.md` (this file)
6. `DOCTRINE.md`
7. <REPO-SPECIFIC: validators, e.g. `tools/verify_chain.py`>

## Conflict precedence

1. `CONSTITUTION.md`
2. `KRINEIA.md`
3. `AGENTS.md` (this file)
4. Schemas / tests / validators
5. `DOCTRINE.md`
6. `README.md`
7. Other docs

## Allowed work

<REPO-SPECIFIC: what agents may do without escalation.>

## Risky work (requires bus PROPOSAL or human approval)

<REPO-SPECIFIC: what agents may do only with escalation.>

## Forbidden work

<REPO-SPECIFIC: what agents may never do.>

## Validation

<REPO-SPECIFIC: the deterministic admission gate command, e.g. `python tools/verify_chain.py <chain>`>

## Receipts

<REPO-SPECIFIC: which changes require KRINEIA receipts. Reference `KRINEIA.md` for chain details.>

## Handoffs

Material changes and session transfers require a handoff note under `docs/handoffs/`. <REPO-SPECIFIC: format/cadence.>

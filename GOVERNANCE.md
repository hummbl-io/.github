# Governance

HUMMBL governance defaults are designed as operational interfaces, not
ceremonial paperwork.

## Authority

- `CONSTITUTION.md` is the binding governance baseline for this repository.
- `DOCTRINE.md` records operational doctrine.
- `KRINEIA.md` records receipt expectations.
- CODEOWNERS remains repository-specific for downstream repositories.

## Governed Throughput

Default issue forms and PR templates should collect only fields that affect
routing, review, CI, board state, or audit receipts. See
`docs/research/GOVERNED_THROUGHPUT_DEFAULTS.md`.

## Overrides

Downstream repositories may override defaults with local `.github/` files when
their runtime, security, or product surface requires narrower controls. Local
overrides should preserve equivalent boundary, source-status, change-class, and
evidence signals unless another machine-readable gate captures them.

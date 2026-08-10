# Contributing to HUMMBL

Thank you for your interest in contributing to HUMMBL projects. This is the org-wide contributing guide for all repos in `hummbl-dev` that don't ship their own `CONTRIBUTING.md`.

## Guidelines

- **Python packages**: stdlib-only for runtime dependencies. Test dependencies (pytest) are allowed in `[test]` extras.
- **Commit format**: Conventional Commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).
- **Pull requests**: Branch from `main`, ensure tests pass, squash merge.
- **License**: All contributions are licensed under the repository's license (typically Apache 2.0).

## Process

1. Fork the repository
2. Create a feature branch (`feat/your-feature`)
3. Make your changes with tests
4. Run the test suite (`python -m pytest tests/ -v`)
5. Open a pull request against `main`

## Choosing where to contribute

| Contributor Type | Best Entry |
|---|---|
| Agent engineer | agent-runtime-governance, agent-handoffs, agent-control-plane-patterns |
| Governance/policy | governance-as-code, policy-as-code, compliance-as-code |
| Package/release | packages, homebrew-tap, scoop-bucket, winget-manifests, nix |
| Evidence/research | claim-evidence-ledger, research-source-packets, ai-source-verification |
| Tool builder | hummbl-governance, base120, arbiter, mcp-server |

New to the org? Start at [hummbl-dev/hummbl-dev START_HERE.md](https://github.com/hummbl-dev/hummbl-dev/blob/main/START_HERE.md).

## Repository naming

New repositories must follow the [HUMMBL Repository Naming Convention](docs/REPO_NAMING_CONVENTION.md). In short: lowercase kebab-case, `hummbl-*` prefix for platform infrastructure, `*-as-code` / `*-ops` / `*-private` suffix families for specific repo types.

## Repo maturity

HUMMBL repos move through four maturity levels:

- **seed** — Early idea. No v0.1 boundary yet. Structure may change without notice. Not ready for outside contributors.
- **v0.1-packet** — Repo has a v0.1 boundary, prior art, schema, fixtures, and a receipt. Open for docs/schema/fixture contributions and agent-safe work.
- **active** — Repo ships runnable code and is under continuous development. May or may not be canonical.
- **canonical** — Audited, stable, and referenced as HUMMBL canon. Changes require operator authority and receipts.

Promotion from v0.1-packet to canonical requires an audit, an operator-authority decision, and a receipt.

## What agents can and cannot do

**Agents CAN:**
- Work on docs, schema, and fixture contributions in v0.1-packet repos.
- Create PRs with receipts for governance-bearing changes.
- Close issues that have the required evidence attached.

**Agents CANNOT:**
- Make canonical decisions.
- Promote repos to canonical.
- Close operator-authority issues.
- Approve Phase 1 deployments.

If an issue carries the `operator-authority` or `decision-required` label, stop and hand off to a human.

## Operator authority required

The following decisions are pending operator authority. Agents must not auto-complete them:

- **homebrew-hummbl#3** — pending operator decision
- **mintlify-docs#3** — pending operator decision

## Receipts

Every PR that touches governance-bearing content must include a receipt. A receipt records what changed, why, what was verified, and the authority under which the change was made. PRs without a receipt on governance-bearing changes will be blocked until one is added. Use the `receipt:missing` / `receipt:complete` labels to track this.

## Labels

Label meanings are defined in [docs/FLEET_LABELS.md](docs/FLEET_LABELS.md). Use labels to route work, signal agent safety, and mark authority requirements. Key labels for contributors: `agent-safe`, `agent-hold`, `operator-authority`, `decision-required`, `evidence-needed`, `v0.1-packet`, `canonical-candidate`.

## Questions

Contact: reuben@hummbl.io

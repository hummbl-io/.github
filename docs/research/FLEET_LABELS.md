# HUMMBL Fleet Labels

These labels are organization-level conventions for HUMMBL repositories. Individual repositories may add narrower labels, but shared automation and agent triage should preserve these meanings.

| Label | Meaning |
| --- | --- |
| `fleet-ready` | Work is clear enough for an autonomous agent or maintainer to pick up without additional intake. |
| `needs-owner` | The issue needs a human or repository owner to decide scope, risk, or priority. |
| `ci` | CI, test infrastructure, workflow, runner, or required-check work. |
| `docs` | Documentation, README, runbook, profile, or public content work. |
| `security` | Security scan, hardening, policy, vulnerability follow-up, or secret-handling work. |
| `good-first-agent-task` | Small, bounded task suitable for a low-risk autonomous agent pass. |
| `governance` | Policy, control-plane, review, evidence, or compliance-related work. |
| `maintenance` | Repo hygiene, stale branch cleanup, metadata, archival, or dependency upkeep. |
| `boundary:public` | Public-safe work; can be discussed and reviewed in public issue/PR surfaces. |
| `boundary:private` | Private-bound work; public issues should contain only safe coordination receipts. |
| `boundary:internal` | Internal-only work; route to owner review before exposing details publicly. |
| `boundary:sensitive` | Sensitive work requiring explicit human review before merge or disclosure. |
| `source:none` | No source, prior-art, or canon impact. |
| `source:candidate` | Source candidate needs provenance/licensing review before adoption. |
| `source:prior-art` | Prior-art reference affects context but does not itself canonize a claim. |
| `source:canon-bearing` | Canon-bearing source work requiring authority review and receipt. |
| `change:docs-only` | Documentation-only change with no runtime effect. |
| `change:ci-cd` | CI, workflow, or release automation change. |
| `change:runtime` | Runtime code or behavior change requiring test evidence. |
| `change:governance` | Governance, authority, policy, or audit-control change. |
| `agent:handoff` | Work is structured for agent execution or cross-agent handoff. |
| `intake:complete` | Required intake fields are complete enough for routing. |
| `intake:needs-info` | Required intake fields are incomplete or ambiguous. |
| `receipt:missing` | Work cannot close or merge until an expected receipt is added. |
| `receipt:complete` | Required audit receipt is present. |
| `risk:high` | Extra reviewer caution or owner involvement is required. |
| `v0.1-packet` | Repo has v0.1 boundary, prior art, schema, fixtures, and receipt. |
| `canonical-candidate` | Proposed for HUMMBL canon, under audit. |
| `operator-authority` | Issue requires operator decision, agents must not auto-complete. |
| `agent-safe` | Issue is safe for autonomous agent execution. |
| `agent-hold` | Issue is blocked for agent execution. |
| `decision-required` | Issue requires human decision before proceeding. |
| `evidence-needed` | Issue needs evidence/receipts before closure. |
| `implementation-bearing` | Repo ships runnable code. |
| `pattern-reference` | Repo is docs/schema/fixture only, no runtime code. |
| `external-collab-ready` | Repo is ready for outside contributor participation. |

## Maturity labels

These labels track where a repo sits in the HUMMBL maturity pipeline:

- **`v0.1-packet`** — Repo has a v0.1 boundary, prior art, schema, fixtures, and a receipt. Open for docs/schema/fixture contributions and agent-safe work. Not yet canonical.
- **`canonical-candidate`** — Repo has been proposed for HUMMBL canon and is under audit. Promotion requires an operator-authority decision and a receipt.
- **`agent-safe`** — Issue is safe for autonomous agent execution. Agents may pick it up, complete it, and open PRs without human pre-approval.
- **`agent-hold`** — Issue is blocked for agent execution. Agents must not start work until the hold is cleared.
- **`operator-authority`** — Issue requires an operator decision. Agents must not auto-complete, close, or merge these issues.
- **`decision-required`** — Issue requires a human decision before any further work proceeds. Distinct from `operator-authority` in that it may not carry governance authority, but still needs a human call.

## Usage policy

- Prefer one primary domain label such as `ci`, `docs`, `security`, `governance`, or `maintenance`.
- Add `fleet-ready` only when exit criteria are concrete and the task is not blocked on private context.
- Add `needs-owner` when the wrong autonomous action could create policy, product, legal, or security risk.
- Use `good-first-agent-task` for small tasks that can be completed with local repo evidence and standard checks.
- Use governed-throughput labels only when they affect routing, automation,
  board state, review authority, or audit receipts.

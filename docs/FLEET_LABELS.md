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

## Usage policy

- Prefer one primary domain label such as `ci`, `docs`, `security`, `governance`, or `maintenance`.
- Add `fleet-ready` only when exit criteria are concrete and the task is not blocked on private context.
- Add `needs-owner` when the wrong autonomous action could create policy, product, legal, or security risk.
- Use `good-first-agent-task` for small tasks that can be completed with local repo evidence and standard checks.

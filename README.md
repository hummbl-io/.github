# .github

Organization-wide defaults and profile for [HUMMBL](https://github.com/hummbl-io).

- `profile/README.md` — Org profile displayed on github.com/hummbl-io
- `CONTRIBUTING.md` — Default contributing guide for all repos
- `SECURITY.md` — Default security reporting policy
- `.github/ISSUE_TEMPLATE/` — Default issue templates for agent handoffs, source candidates, governance gates, repo hardening, public collaboration, bugs, CI failures, docs, repo hygiene, and security follow-up
- `pull_request_template.md` / `PULL_REQUEST_TEMPLATE.md` — Default governed PR interface for linked issue, boundary, source status, change class, and evidence
- `docs/GOVERNED_THROUGHPUT_DEFAULTS.md` — Inheritance, override, label, and report-only check specification
- `docs/FLEET_LABELS.md` — Shared label meanings for agent and maintainer triage

These files apply to all repos in the org that don't have their own versions.

## CI Posture

This repository provides organization-wide GitHub defaults and profile content. It does not currently run GitHub Actions because the repo has no package, generated artifact, or runtime surface.

Validation is manual:

- Preview Markdown changes in GitHub rendering.
- Confirm issue and PR templates render correctly before broad use.
- Add CI only if this repo gains generated profile assets, template validation scripts, or release automation.


## HUMMBL Ecosystem

This repo is part of the [HUMMBL](https://github.com/hummbl-io) AI governance architecture.

| Repo | Purpose |
|------|---------|
| [hummbl-governance](https://github.com/hummbl-io/hummbl-governance) | Governance runtime — kill switch, circuit breaker, cost governor, 34 primitives |
| [mcp-server](https://github.com/hummbl-io/mcp-server) | MCP server for Base120 mental models — 120 reasoning operators for Claude/Cursor |
| [base120](https://github.com/hummbl-io/base120) | 120 mental models for structured reasoning — stdlib-only Python library |
| [crab](https://github.com/hummbl-io/crab) | CRAB protocol — Check, Reason, Act, Bus for multi-agent turn execution |
| [docs](https://github.com/hummbl-io/docs) | Canonical public documentation — Mintlify-powered |
| [hummbl-toolkit](https://github.com/hummbl-io/hummbl-toolkit) | HUMMBL utility toolkit |

Learn more at [hummbl.io](https://www.hummbl.io).

---

## Author

**Reuben Bowlby** — Founder, [HUMMBL](https://github.com/hummbl-io)

- GitHub: [@hummbl-dev](https://github.com/hummbl-dev)
- X/Twitter: [@ReubenBowlby](https://x.com/ReubenBowlby)
- LinkedIn: [reuben-bowlby](https://www.linkedin.com/in/reuben-bowlby/)
- Website: [hummbl.io](https://www.hummbl.io)

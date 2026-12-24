# .github

Organization-wide defaults, profile, and governance framework for [HUMMBL](https://github.com/hummbl-io).

- `profile/README.md` — Official organization profile displayed on [github.com/hummbl-io](https://github.com/hummbl-io)
- `CONTRIBUTING.md` — Default contributing guide for all repos
- `SECURITY.md` — Default security reporting policy
- `.github/ISSUE_TEMPLATE/` — Default issue templates for agent handoffs, source candidates, governance gates, repo hardening, public collaboration, bugs, CI failures, docs, repo hygiene, and security follow-up
- `PULL_REQUEST_TEMPLATE.md` — Default governed PR interface for linked issue, boundary, source status, change class, and evidence
- `docs/research/GOVERNED_THROUGHPUT_DEFAULTS.md` — Inheritance, override, label, and report-only check specification
- `docs/research/FLEET_LABELS.md` — Shared label meanings for agent and maintainer triage
- `docs/operations/incident-response.md` — Incident response playbook (severity, timelines, on-call, comms)
- `docs/operations/incident-conventions.md` — Postmortem directory and labeling conventions
- `.github/POSTMORTEM_TEMPLATE.md` — Blameless postmortem document template
- `.github/ISSUE_TEMPLATE/incident.md` — Standard incident tracking issue template

## Incident Response

This repository hosts the org-wide incident response framework:

- **Playbook:** [`docs/operations/incident-response.md`](docs/operations/incident-response.md) — severity definitions (Sev0–Sev3), response timelines, on-call expectations, communication channels, and postmortem requirements.
- **Conventions:** [`docs/operations/incident-conventions.md`](docs/operations/incident-conventions.md) — repositories should maintain `docs/postmortems/`; Sev0–Sev2 require a postmortem within 48h.
- **Templates:** [`.github/POSTMORTEM_TEMPLATE.md`](.github/POSTMORTEM_TEMPLATE.md) and [`.github/ISSUE_TEMPLATE/incident.md`](.github/ISSUE_TEMPLATE/incident.md).
- **Labels:** `incident`, `outage`, `postmortem`, `sev:critical`, `sev:high`, `sev:medium`, `sev:low` — applied across active repositories.

These files apply to all repos in the org that do not carry local overrides.

## CI Posture

The [shared PR check](docs/research/GOVERNED_PR_CHECK.md) runs when invoked by another workflow.

This repository provides organization-wide GitHub defaults and profile content. Validate changes by:

- Preview Markdown changes in GitHub rendering.
- Confirm issue and PR templates render correctly before broad use.
- Maintain alignment with the canonical open-source monorepo [`hummbl-io/oss`](https://github.com/hummbl-io/oss).

## HUMMBL Ecosystem

HUMMBL is open-source infrastructure for governed agent fleets: a coordination bus, governance primitives (kill switches, circuit breakers, delegation tokens, verifiable receipts), executable mental models (Base120), and a cognition layer that runs inside your Python environment.

| Resource | Purpose |
| :--- | :--- |
| [hummbl-io/oss](https://github.com/hummbl-io/oss) | Public source, package documentation, tests, and release workflows |
| [HUMMBL Governance on PyPI](https://pypi.org/project/hummbl-governance/) | Published governance package and release metadata |
| [Base120 on PyPI](https://pypi.org/project/base120/) | Published structured-reasoning package and release metadata |
| [Organization profile](profile/README.md) | Public introduction and a versioned Python example |

Package metadata and the source revision determine the applicable capabilities,
dependencies, and test results. See the linked sources for current details.

Learn more at [hummbl.io](https://www.hummbl.io).

---

## Author

**Reuben Bowlby** — Founder & Principal Architect, [HUMMBL](https://github.com/hummbl-io)

- GitHub: [@hummbl-dev](https://github.com/hummbl-dev)
- X/Twitter: [@ReubenBowlby](https://x.com/ReubenBowlby)
- LinkedIn: [reuben-bowlby](https://www.linkedin.com/in/reuben-bowlby/)
- Website: [hummbl.io](https://www.hummbl.io)

## License

Apache-2.0. See [LICENSE](LICENSE).

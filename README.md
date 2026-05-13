# .github

Organization-wide defaults and profile for [HUMMBL](https://github.com/hummbl-dev).

- `profile/README.md` — Org profile displayed on github.com/hummbl-dev
- `CONTRIBUTING.md` — Default contributing guide for all repos
- `SECURITY.md` — Default security reporting policy
- `.github/ISSUE_TEMPLATE/` — Default issue templates for bugs, CI failures, docs, governance gaps, repo hygiene, and security follow-up
- `pull_request_template.md` — Default PR summary, validation, risk, and governance checklist
- `docs/FLEET_LABELS.md` — Shared label meanings for agent and maintainer triage

These files apply to all repos in the org that don't have their own versions.

## CI Posture

This repository provides organization-wide GitHub defaults and profile content. It does not currently run GitHub Actions because the repo has no package, generated artifact, or runtime surface.

Validation is manual:

- Preview Markdown changes in GitHub rendering.
- Confirm issue and PR templates render correctly before broad use.
- Add CI only if this repo gains generated profile assets, template validation scripts, or release automation.

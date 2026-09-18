# AGENTS.md — .github

## Project

**.github** — HUMMBL organization-wide defaults and profile content. No language, no runtime, no package — purely Markdown templates and org metadata.

## Scope

- In scope: Org profile (`profile/README.md`), default `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CODEOWNERS`, issue templates (`.github/ISSUE_TEMPLATE/`), `pull_request_template.md`, shared label definitions (`docs/research/FLEET_LABELS.md`), governance defaults under `governance/`
- Out of scope: Per-repo CI workflows, package code, runtime logic, anything that belongs in a specific repo

## Setup

No build or install step. Clone and edit Markdown directly:

```bash
git clone https://github.com/hummbl-io/.github.git
cd .github
```

## Testing

No automated test suite. Validation is manual:

- Preview Markdown changes in GitHub rendering
- Confirm issue and PR templates render correctly before broad use
- Verify label definitions in `docs/research/FLEET_LABELS.md` match actual org labels

## Conventions

- Markdown-only content; no application code
- Files here apply to all repos in the org that don't have their own versions
- Commit format: Conventional Commits
- Branch naming: `type/agent/short-desc`
- License: inherit org policy

## CI

No CI runs — the repo has no package, generated artifact, or runtime surface. Add CI only if this repo gains generated profile assets, template validation scripts, or release automation.

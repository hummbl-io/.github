# DOCTRINE.md - .github

**Status:** v0.1
**Steward:** HUMMBL Research Institute

## 1. Thesis
This repo holds organization-wide defaults and the public profile for the HUMMBL GitHub organization. The bet is that centralized, version-controlled defaults — issue templates, PR templates, security policy, contributing guide, and fleet labels — produce more consistent governance across repos than per-repo configuration.

Every repo in the org inherits these defaults unless it provides its own override. This makes the .github repo the single point of truth for cross-cutting concerns that apply to the entire fleet.

## 2. Conceptual vocabulary
- **Org profile** — profile/README.md displayed on github.com/hummbl-dev.
- **Fleet labels** — shared label definitions (docs/FLEET_LABELS.md) for agent and maintainer triage.
- **Default template** — issue or PR template applied to repos without their own.
- **Security policy** — SECURITY.md defining vulnerability reporting for all repos.

## 3. Design principles
1. Defaults are inherited, not copied — repos override only when they diverge.
2. Templates encode governance — PR templates include validation, risk, and governance checklists.
3. Labels are shared vocabulary — fleet labels mean the same thing across all repos.
4. No CI by default — this repo has no package, generated artifact, or runtime surface.
5. Validation is manual — preview Markdown changes in GitHub rendering before broad use.

## 4. Boundaries
- Not a code repository — configuration and templates only.
- Not a per-repo governance store — each repo owns its own DOCTRINE.md and ADRs.
- Not a CI/CD pipeline — no GitHub Actions run here.
- Not a replacement for repo-level CODEOWNERS.

## 5. Open questions
- Should fleet labels be enforced via automation or remain convention?
- When should a repo override org-level defaults vs. conform?
- Should the org profile link to a fleet dashboard or remain static?

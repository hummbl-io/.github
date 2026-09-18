# Remaining GitHub Enforcement Gaps

Date: 2026-04-01

## Added In This Pass

- Org default `CODEOWNERS`
- Org default PR template
- Org default issue templates

## Not Yet Enforced At Platform Level

- Branch protection / rulesets on core repositories
- Merge strategy standardization across repos
- Default branch normalization for all repositories
- Repo lifecycle cleanup for placeholder and low-signal repositories
- Repo-local CODEOWNERS on sensitive codebases

## Suggested Order

1. Normalize default branches
2. Apply rulesets to core repos
3. Add repo-local CODEOWNERS to sensitive repos
4. Triage and reduce stale or low-signal repositories
5. Tune Dependabot to keep review queues manageable

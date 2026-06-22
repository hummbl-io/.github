# Governance Sweep Playbook

Operational playbook for fleet-wide governance sweeps across `hummbl-dev` repositories.

## .gitignore Tailoring

During governance sweeps, a `.gitignore` template is applied to repositories. The template
must be tailored to the repository's primary language/stack, not applied uniformly.

### Language-to-Template Mapping

| Stack | Template Source | Key Entries |
|-------|----------------|-------------|
| Python | `__pycache__/`, `*.pyc`, `.venv/`, `.pytest_cache/`, `.coverage` | Standard Python ignores |
| Node.js | `node_modules/`, `dist/`, `.next/`, `*.log` | Standard JS/TS ignores |
| Rust | `target/`, `Cargo.lock` (for binaries) | Standard Rust ignores |
| Go | `*.exe`, `*.test`, `*.out` | Standard Go ignores |
| Docs-only | `.DS_Store`, `Thumbs.db` | Minimal ignores |
| Mixed | Union of all applicable templates | Combine as needed |

### Process

1. Identify the repo's primary language via `gh api repos/hummbl-dev/{repo}/languages`
2. Select the appropriate template from the mapping above
3. Merge with any repo-specific ignores (check for custom patterns in the existing `.gitignore`)
4. Apply the tailored `.gitignore`
5. Commit with message: `chore: tailor .gitignore for {language} stack`

### Repos Exempt from .gitignore Changes

- `.github` (org metadata repo — minimal ignores only)
- Archived repos (no changes needed)
- Forks that track upstream closely (avoid conflicts with upstream `.gitignore`)

## Branch Protection Verification

For each active public repo, verify:

1. `main` branch is protected
2. Required status checks are enabled
3. PR reviews are required (at least 1 approval)
4. Force pushes are disabled
5. Branch deletions are disabled

Use: `gh api repos/hummbl-dev/{repo}/branches/main/protection`

## Stale Branch Cleanup

For each repo, identify branches that:

- Have no open PR
- Are >30 days behind `main`
- Have no recent commits (>14 days)

Delete after verification. See `hummbl-governance#62` for an example cleanup.

## License and SECURITY.md Verification

For each active repo, verify:

1. `LICENSE` file exists and matches the intended license
2. `SECURITY.md` exists with a supported versions table and reporting channel
3. README license badge matches the actual LICENSE file

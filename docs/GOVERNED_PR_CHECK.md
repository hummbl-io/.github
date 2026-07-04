# Governed PR Check

`governed-pr-check` is the first executable validation layer for the Governed
Throughput defaults. It is intentionally report-only by default.

## What It Checks

- linked issue presence,
- exactly one boundary selection,
- exactly one source-status selection,
- exactly one change-class selection,
- non-placeholder evidence,
- canon/official claims without a gate marker,
- public-boundary PRs that mention private/internal markers,
- runtime changes without test evidence or a no-runtime declaration,
- governance-sensitive file changes without an owner-review path.

The check reports warnings. It should not become a required blocking check until
pilot repositories show acceptable false-positive rates.

## Reusable Workflow

Pilot repositories can call the default workflow:

```yaml
name: Governed PR Check

on:
  pull_request:
    types: [opened, edited, synchronize, reopened, ready_for_review]

permissions:
  contents: read
  pull-requests: read

jobs:
  governed-pr-check:
    uses: hummbl-dev/.github/.github/workflows/governed-pr-check.yml@main
    with:
      fail-on-findings: false
```

Keep `fail-on-findings` set to `false` during the pilot phase.

## Local Validation

```bash
python3 .github/scripts/governed_pr_check.py \
  --body-file pr-body.md \
  --files-json pr-files.json
```

`pr-files.json` should be the GitHub pull-request files API payload. If omitted,
body-only checks still run.

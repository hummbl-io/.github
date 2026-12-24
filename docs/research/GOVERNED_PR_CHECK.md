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

Call the workflow from a pull request event. Replace `REVIEWED_COMMIT_SHA`
with the full SHA of a reviewed revision of this repository. The job uses
GitHub-hosted Ubuntu for public callers and keeps the existing Linux runner
pool for private callers. It reads [all changed filenames](https://docs.github.com/en/rest/pulls/pulls#list-pull-requests-files)
in pages of 100. Missing counts, inconsistent results or more than 3,000
files stop the job before a partial report can be produced. This is an
input error even when policy findings are advisory.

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
    uses: hummbl-io/.github/.github/workflows/governed-pr-check.yml@REVIEWED_COMMIT_SHA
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

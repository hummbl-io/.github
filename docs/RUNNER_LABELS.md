# Self-Hosted Runner Label Convention

**Status:** Active — 2026-08-12
**Scope:** All self-hosted runners in the `hummbl-dev-org` GitHub organization.

## Why labels matter

Runner labels are how GitHub Actions routes jobs to machines. A workflow's
`runs-on` list must match a subset of a runner's labels for the job to land
there. Bad labels mean jobs that can't route, route to the wrong machine, or
silently fail when a specific machine is down.

This convention exists because we had two runners with identical label sets
and no per-machine identity — when one runner had an infrastructure issue,
there was no way to route jobs to the other one specifically.

## Three label tiers

| Tier | Format | Examples | Who sets it |
|------|--------|----------|-------------|
| **Platform** | (GitHub-managed) | `self-hosted`, `Linux`, `X64` | Auto-assigned based on OS/arch. Don't customize. |
| **Pool** | `<host>` | `anvil` | Any machine in a host family. Add when a new machine joins the family. |
| **Instance** | `<host>-<n>` | `anvil-2`, `anvil-3` | One specific machine. Required on every runner. |
| **Role** | bare word | `ci`, `research`, `arbiter` | Work category. Add when a workflow category needs routing. |

No prefixes. `ci` means CI work — `route-ci` means the same thing with more
typing. If you ever need capability labels (GPU, non-WSL), add them as bare
words then (`gpu`, `rtx3080`). Don't invent prefix schemes for labels that
don't exist yet.

## Current runners

| Runner | Platform | Pool | Instance | Role |
|--------|----------|------|----------|------|
| `anvil-wsl-ci-2` | `self-hosted`, `Linux`, `X64` | `anvil` | `anvil-2` | `ci`, `research`, `arbiter` |
| `anvil-wsl-ci-3` | `self-hosted`, `Linux`, `X64` | `anvil` | `anvil-3` | `ci`, `research`, `arbiter` |

## How workflows target runners

```yaml
# Any self-hosted Linux runner
runs-on: [self-hosted, Linux, X64]

# Any anvil machine (pool)
runs-on: [self-hosted, Linux, X64, anvil]

# CI work on any anvil machine
runs-on: [self-hosted, Linux, X64, anvil, ci]

# A specific machine (debugging, special hardware)
runs-on: [self-hosted, Linux, X64, anvil-3]
```

## Adding a new runner

1. Name it `<host>-<role>-<n>` (e.g., `anvil-wsl-ci-4`).
2. Set labels: platform (auto), pool (`<host>`), instance (`<host>-<n>`),
   and the role labels it should serve.
3. Add it to the table above.

## Adding a new role label

1. Pick a bare word that describes the work category (`ci`, `research`,
   `arbiter`, `papers`, `governance`).
2. Add it to every runner that should serve that category.
3. Reference it in workflows as `runs-on: [self-hosted, Linux, X64, <role>]`.

## Labels we dropped (2026-08-12)

| Old label | Reason |
|-----------|--------|
| `hummbl-ci` | Replaced by `ci` — the `hummbl-` prefix added no information |
| `hummbl-papers` | Not referenced in any workflow — appeared unused |
| `hummbl-governance` | Not referenced in any workflow — appeared unused |
| `hummbl-agent` | Not referenced in any workflow — appeared unused |
| `wsl` | Redundant with `anvil` while all anvil machines are WSL. Re-add if a non-WSL anvil machine joins. |
| `founder-mode` | Orphan — was in 2 workflow `runs-on` lines but never on any runner |

## Managing labels

Labels are set via the GitHub API or runner `config.sh`:

```bash
# Via API (org-level runners)
gh api orgs/hummbl-dev-org/actions/runners/<id>/labels -X PUT \
  --input labels.json

# Via config.sh (on the runner machine)
./config.sh --labels "anvil,anvil-2,ci,research,arbiter"
```

Platform labels (`self-hosted`, `Linux`, `X64`) are auto-assigned and cannot
be changed. Only custom labels are managed via the API or `config.sh`.

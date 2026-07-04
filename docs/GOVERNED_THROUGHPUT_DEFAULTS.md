# Governed Throughput Defaults

This document specifies the organization-level default intake interface for
public HUMMBL repositories.

## Doctrine

No ceremonial checkboxes. Every required field must route work, block unsafe
merge, reduce reviewer ambiguity, or preserve an audit receipt.

## Current Default Surface

- `.github/ISSUE_TEMPLATE/agent-handoff.yml`
- `.github/ISSUE_TEMPLATE/source-candidate.yml`
- `.github/ISSUE_TEMPLATE/governance-gate.yml`
- `.github/ISSUE_TEMPLATE/repo-hardening.yml`
- `.github/ISSUE_TEMPLATE/public-collaboration.yml`
- `pull_request_template.md`
- `PULL_REQUEST_TEMPLATE.md`

The two PR template files are intentionally identical while the fleet migrates
away from duplicate casing. Do not change one without changing the other.

## Inheritance And Overrides

- Defaults in `hummbl-dev/.github` apply only when a target repository does not
  define the same local community-health file.
- A target repo with a local `.github/ISSUE_TEMPLATE/` directory may override
  or hide default issue forms.
- A target repo with a local PR template overrides the default PR template.
- CODEOWNERS remains repository-specific and is not inherited from this repo.
- Workflows remain repository-specific unless a repo explicitly calls a reusable
  workflow or copies a workflow template.

Local overrides are allowed when they reduce risk or match a repo's runtime
surface. They should not remove boundary, source-status, change-class, or
evidence fields unless another machine-readable gate preserves the same signal.

## Required Field Budget

Required issue-form fields should stay sparse:

- boundary or gate type,
- source status when source/canon state can change,
- work/change class,
- concrete decision or requested output,
- evidence, receipt, or exit criteria.

Optional context is allowed, but required fields must affect routing, review,
CI, board state, or audit.

## Label Consequences

Labels are routing/state bits, not decoration.

| Family | Consequence |
| --- | --- |
| `boundary:*` | Drives public/private review and privacy checks. |
| `source:*` | Routes source/canon-bearing work to provenance review. |
| `change:*` | Selects reviewer path and required validation evidence. |
| `agent:*` | Marks work eligible for agent pickup or handoff tracking. |
| `intake:*` | Records whether required intake is complete. |
| `receipt:*` | Tracks missing or complete audit receipt state. |
| `risk:*` | Escalates review priority and merge caution. |

Do not create labels unless an agent, reviewer, board, or check will use them.

## Report-Only Governed PR Check

The first enforcement step should be report-only. It should warn when:

- no linked issue is present,
- no boundary is selected,
- more than one boundary is selected,
- no source status is selected,
- more than one source status is selected,
- no change class is selected,
- evidence is blank or placeholder-only,
- canon, canonical, verified, or official claims appear without a gate marker,
- public-boundary work includes private-only markers,
- code/runtime changes lack test evidence or a docs-only declaration,
- governance-sensitive files change without an owner review path.

Only promote this check to required status after pilot repositories demonstrate
acceptable false-positive rates.

## Pilot Receipt

A complete pilot should show the path:

issue form -> PR template -> report-only check -> reviewer gate -> receipt.

The receipt should include changed files, branch, PR URL, checks run, review
state, limitations, and any repo-local override needed for adoption.

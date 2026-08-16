# Incident Conventions

> **Version:** 1.0
> **Owner:** hummbl-io Engineering
> **Last updated:** 2026-08-16

This document defines the conventions all hummbl-io repositories should follow for incident response and postmortem documentation.

---

## Postmortem Directory Convention

All repositories in the hummbl-io organization should maintain a `docs/postmortems/` directory for storing incident postmortem documents.

```
<repo>/
  docs/
    postmortems/
      2026-08-15-database-outage.md
      2026-08-10-api-degradation.md
      ...
```

### File Naming Convention

Postmortem files should be named using the format:

```
YYYY-MM-DD-<short-incident-name>.md
```

Examples:
- `2026-08-15-database-outage.md`
- `2026-08-10-api-degradation.md`
- `2026-07-28-ci-pipeline-failure.md`

## Postmortem Requirements

### When a Postmortem is Required

| Severity | Postmortem Required | Deadline |
|----------|-------------------|----------|
| Sev0 (Critical) | Yes | Within 48 hours of resolution |
| Sev1 (High) | Yes | Within 48 hours of resolution |
| Sev2 (Medium) | Yes | Within 48 hours of resolution |
| Sev3 (Low) | Optional | N/A |

### Postmortem Process

1. **Create the postmortem file** in the relevant repo's `docs/postmortems/` directory using the [postmortem template](../POSTMORTEM_TEMPLATE.md).
2. **Apply the `postmortem` label** to the incident tracking issue.
3. **Reference the postmortem file** in the tracking issue — add a comment or update the issue body with a link to the postmortem file path.
4. **Schedule a blameless review** meeting within 1 week of resolution.
5. **Track action items** as separate issues with owners and due dates.

## Incident Tracking Issue Convention

All incidents should be tracked using a GitHub issue with:

- **Title format:** `[INCIDENT] <brief description>`
- **Labels:** `incident` + appropriate `sev:*` label
- **Issue body:** Use the [incident issue template](../ISSUE_TEMPLATE/incident.md) sections (Summary, Impact, Timeline, Root Cause, Action Items, Lessons Learned)

### Linking Postmortems to Issues

Once a postmortem is written, update the tracking issue:

1. Add the `postmortem` label to the issue.
2. Add a comment referencing the postmortem file:
   ```
   Postmortem: docs/postmortems/YYYY-MM-DD-<incident-name>.md
   ```

## Label Usage

| Label | When to use |
|-------|-------------|
| `incident` | On the tracking issue for any active or recently resolved incident |
| `outage` | On the tracking issue when the incident involves a complete service outage |
| `postmortem` | On the tracking issue once the postmortem document has been written |
| `sev:critical` | Sev0 incidents — total outage, data loss |
| `sev:high` | Sev1 incidents — major functionality broken |
| `sev:medium` | Sev2 incidents — partial degradation |
| `sev:low` | Sev3 incidents — minor issue, workaround exists |

## Cross-Repository Incidents

When an incident spans multiple repositories:

1. Create the primary tracking issue in the repo that owns the root cause service.
2. Reference the primary issue from any secondary issues in affected repos.
3. Write the postmortem in the repo that owns the root cause service.
4. If no single root cause repo can be determined, use the `.github` repo for the postmortem.

---

> See the [Incident Response Playbook](incident-response.md) for full response procedures, severity definitions, and on-call expectations.

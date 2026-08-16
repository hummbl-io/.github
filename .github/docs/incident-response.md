# Incident Response Playbook

> **Version:** 1.0
> **Owner:** hummbl-io Engineering
> **Last updated:** 2026-08-16

This document defines the hummbl-io incident response framework: severity levels, response timelines, on-call expectations, communication protocols, and postmortem requirements.

---

## Severity Definitions

| Severity | Name | Description | Examples |
|----------|------|-------------|----------|
| **Sev0** | Critical | Total service outage or catastrophic data loss. All users affected. No workaround. | Production down, database corruption, auth service failure |
| **Sev1** | High | Major functionality broken for a significant subset of users. No workaround. Revenue-impacting. | Payment processing down, API returning 5xx for core endpoints, CI/CD pipeline broken |
| **Sev2** | Medium | Partial degradation or non-core functionality broken. Workaround exists. | Degraded performance, non-critical feature unavailable, staging environment down |
| **Sev3** | Low | Minor issue with minimal user impact. Full workaround available. | Cosmetic bug in production, intermittent non-critical errors, documentation issue |

## Response Timeline Expectations

| Severity | Initial Response | Mitigation Target | Resolution Target | Postmortem Required |
|----------|-----------------|-------------------|-------------------|---------------------|
| **Sev0** | 15 minutes | 1 hour | 4 hours | Yes — within 48h |
| **Sev1** | 1 hour | 4 hours | 24 hours | Yes — within 48h |
| **Sev2** | 4 hours | 24 hours | 72 hours | Yes — within 48h |
| **Sev3** | 24 hours | Next business day | Best effort | No (optional) |

**Definitions:**
- **Initial Response:** Time from alert/detection to first human acknowledgement and investigation start.
- **Mitigation Target:** Time to reduce impact (not necessarily full fix — could be a rollback, feature flag, or traffic shifting).
- **Resolution Target:** Time to full fix and service restoration.
- **Postmortem Required:** A postmortem document must be created within the specified window after resolution.

## On-Call Expectations

### Rotation
- On-call rotation follows a weekly schedule (Monday 00:00 UTC to Monday 00:00 UTC).
- Primary on-call handles all incoming alerts. Secondary on-call is backup for escalations.
- On-call schedule is maintained in the team calendar and announced in the incident channel.

### Responsibilities
- **Primary on-call:** Acknowledge alerts within the severity response time. Coordinate investigation. Make mitigation decisions. Declare incident severity.
- **Secondary on-call:** Available for escalation if primary is unreachable. Assists with investigation when needed.
- **Incident Commander (IC):** For Sev0 and Sev1, the primary on-call becomes the IC. The IC coordinates response, assigns tasks, and owns communication. The IC does not fix the issue directly — they coordinate.

### Escalation
1. Alert fires → Primary on-call acknowledged within response SLA.
2. If no acknowledgement within 2x response SLA → Secondary on-call paged.
3. If secondary does not respond within 1x response SLA → Engineering manager paged.
4. For Sev0: If no response within 30 minutes → CTO/VP Engineering paged.

## Communication Channels

### Internal Communication
- **Incident channel:** `#incidents` (Slack) — all incident coordination happens here.
- **Status updates:** The IC posts status updates to `#incidents` every 30 minutes for Sev0/Sev1, every 2 hours for Sev2.
- **Status page:** For Sev0/Sev1, update the public status page (if applicable) within 15 minutes of declaration.

### External Communication
- **Sev0/Sev1:** Post a public status update within 30 minutes. Update every hour until resolved.
- **Sev2:** Post a public status update within 2 hours if user-facing.
- **Sev3:** No external communication required unless customer-reported.

### Stakeholder Notification
- **Sev0:** Notify CTO, VP Engineering, and customer success immediately.
- **Sev1:** Notify engineering manager and customer success within 1 hour.
- **Sev2:** Notify engineering manager within 4 hours.
- **Sev3:** No stakeholder notification required.

## Incident Lifecycle

### 1. Detection
- Automated alert (monitoring, health check, error rate spike)
- User report (support ticket, social media)
- Internal discovery (engineer notices anomaly)

### 2. Declaration
- On-call engineer declares an incident in `#incidents`.
- Create a tracking issue in the relevant repo with the `incident` label and appropriate `sev:*` label.
- Assign an Incident Commander.

### 3. Response
- IC coordinates investigation and mitigation.
- Status updates posted at regular intervals.
- Mitigation applied as soon as root cause is understood (or earlier if a safe rollback is available).

### 4. Resolution
- Service confirmed restored.
- Monitoring shows normal operation for 30 minutes.
- IC declares incident resolved.
- Tracking issue updated with resolution time.

### 5. Postmortem
- Postmortem document created within 48 hours of resolution (for Sev0–Sev2).
- Postmortem review meeting scheduled within 1 week.
- Action items tracked to completion.

## Postmortem Requirements

### When Required
- **Sev0:** Always — within 48 hours of resolution.
- **Sev1:** Always — within 48 hours of resolution.
- **Sev2:** Always — within 48 hours of resolution.
- **Sev3:** Optional — recommended but not required.

### Postmortem Process
1. IC or designated author creates a postmortem markdown file in `docs/postmortems/` of the relevant repo.
2. File name format: `YYYY-MM-DD-<short-incident-name>.md`.
3. Use the [postmortem template](../POSTMORTEM_TEMPLATE.md).
4. Apply the `postmortem` label to the tracking issue and reference the postmortem file path.
5. Schedule a blameless postmortem review meeting within 1 week.
6. Action items from the postmortem are tracked as issues with owners and due dates.

### Blameless Postmortem Principles
- Focus on systems and processes, not individuals.
- Everyone acted with the best intentions and the information they had.
- The goal is learning and prevention, not assigning blame.
- Document what happened factually — avoid speculation.

## Incident Labels

The following labels should be available on all key repos:

| Label | Color | Purpose |
|-------|-------|---------|
| `incident` | `#D93F0B` (red) | Active or recently resolved incident |
| `outage` | `#B60205` (dark red) | Complete service outage |
| `postmortem` | `#0E8A16` (green) | Postmortem tracking issue |
| `sev:critical` | `#B60205` | Sev0 incidents |
| `sev:high` | `#D93F0B` | Sev1 incidents |
| `sev:medium` | `#FBCA04` | Sev2 incidents |
| `sev:low` | `#0E8A16` | Sev3 incidents |

## Issue Template

Use the [incident issue template](../ISSUE_TEMPLATE/incident.md) for all incident tracking issues. The template includes sections for Summary, Impact, Timeline, Root Cause, Action Items, and Lessons Learned.

---

> This playbook is a living document. Propose changes via PR to `.github/docs/incident-response.md`.

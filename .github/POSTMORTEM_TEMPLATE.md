# Postmortem: <Incident Title>

> **Status:** [Draft / Complete]
> **Authors:** @<github-username>
> **Date:** YYYY-MM-DD
> **Severity:** [Sev0 / Sev1 / Sev2]
> **Incident Date:** YYYY-MM-DD
> **Tracking Issue:** #<issue-number>

---

## Summary

> One-paragraph executive summary of the incident: what happened, the impact, and the resolution. This should be understandable by someone outside the engineering team.

## Impact

| Metric | Value |
|--------|-------|
| **Duration** | <X hours/minutes> |
| **Users affected** | <number or percentage> |
| **Revenue impact** | <$amount or "none"> |
| **Data impact** | <data loss/corruption or "none"> |
| **Services impacted** | <list> |

## Timeline (UTC)

> Chronological timeline of the incident. All times in UTC. Include detection, investigation, mitigation, and resolution milestones.

| Time (UTC) | Event | Action taken |
|------------|-------|-------------|
| YYYY-MM-DD HH:MM | <event> | <action> |
| YYYY-MM-DD HH:MM | <event> | <action> |
| YYYY-MM-DD HH:MM | <event> | <action> |
| YYYY-MM-DD HH:MM | <event> | <action> |
| YYYY-MM-DD HH:MM | <event> | <action> |

## Root Cause Analysis (5 Whys)

> Use the 5 Whys technique to drill down to the fundamental cause. Be honest and blameless.

1. **Why did the incident occur?** <answer>
2. **Why did <answer 1> happen?** <answer>
3. **Why did <answer 2> happen?** <answer>
4. **Why did <answer 3> happen?** <answer>
5. **Why did <answer 4> happen?** <answer>

**Root cause:** <concise statement of the fundamental cause>

## Contributing Factors

> Conditions or decisions that made the incident more likely or more severe, but were not the direct root cause.

-
-
-

## What Went Well

> Things that worked correctly during the incident response. Be specific.

-
-
-

## What Went Wrong

> Things that did not work as expected during the incident response. Focus on systems and processes, not individuals.

-
-
-

## Action Items

> Concrete, trackable tasks to prevent recurrence and improve response. Each must have an owner and due date.

| # | Action item | Owner | Due date | Tracking |
|---|------------|-------|----------|----------|
| 1 | <description> | @<username> | YYYY-MM-DD | #<issue/PR> |
| 2 | <description> | @<username> | YYYY-MM-DD | #<issue/PR> |
| 3 | <description> | @<username> | YYYY-MM-DD | #<issue/PR> |

## Lessons Learned

> Broader takeaways that may apply beyond this specific incident.

-
-
-

---

> **Note:** This postmortem follows the hummbl-io [Incident Response Playbook](../docs/incident-response.md). Postmortems are required for all Sev0–Sev2 incidents and must be completed within 48 hours of incident resolution.

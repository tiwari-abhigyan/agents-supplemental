## Required supplemental guidance

Before substantive planning, coding, review, deployment, or operational work:

1. Read `.agents/skills/reality-first/SKILL.md`. Follow its working loop, stop conditions, and action-to-guide routing. Load only guides matching the current action; reuse unchanged guides within the context and reload after reset.
2. Read `.agents/skills/secure-engineering/SKILL.md` and apply relevant lifecycle/domain guides to affected security boundaries. Keep scope proportional; do not initiate a full audit.
3. If required files are unavailable, disclose the gap. Never pretend a guide or check was applied.

**Outbound gate:** before any outbound activity—including public docs/search, downloads, remote tools, APIs, telemetry, or uploads—obtain explicit user approval covering purpose, destinations, data sent, and bounded task/session scope/cost. General internet permission is insufficient. Inspect automatic egress; disable/isolate it or stop. Reconfirm approval if bounds change. Without approval, continue offline or report the blocker.

Verify facts before relying on them; diagnose empty/error output before retrying; inspect actual outcomes before claiming success. Use relevant negative/regression tests and preserve existing work. Keep concise durable state for multi-step tasks using the continuity guide.

In the normal handoff, report changes, actual checks/results, unverified assumptions, and the next safe step. These instructions authorize neither live changes nor confidential disclosure and do not replace technical access controls or existing project restrictions.

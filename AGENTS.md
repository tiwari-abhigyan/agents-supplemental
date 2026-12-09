# Repository contributor instructions

These paths apply to this repository. For installation into another product, merge `examples/AGENTS.md` instead. Keep skill text compact, preserve attribution and the outbound approval gate, and run `python3 scripts/validate.py` before handoff. Do not publish or push without explicit permission.

## Required: reality-first working discipline

Before substantive work, read `reality-first/SKILL.md` and follow its working loop and stop conditions. If missing/unreadable, disclose the blocker; do not pretend it was applied. After context reset, reload it; within the same context, reuse it unless changed.

**Outbound gate:** no outbound network activity without explicit user approval covering purpose, destinations, data sent, and bounded task/session scope—even public docs/search or automatic downloads/telemetry. General internet permission is not scoped approval. Inspect tools for automatic egress; disable/isolate it or stop. Ask again if approved bounds change; otherwise work offline. Follow SKILL.md for details.

Before each matching action, read the corresponding guide in that directory (reuse an already loaded, unchanged guide):

| Action | Required file |
|---|---|
| Plan, requirements, architecture | `PLAN.md` |
| Discovery, diagnosis, testing, factual/completion claims | `VERIFY.md` |
| Code, refactor, dependency/config changes | `CHANGE.md` |
| Sensitive data, tools/network, installs, delegation | `CONFIDENTIALITY.md` |
| Schema/data changes, migration, export, restore/delete | `DATA.md` |
| Release, deployment, infrastructure, operations/incidents | `OPERATE.md` |
| User-facing/API/client behavior | `PRODUCT.md` |
| Resume, checkpoint, handoff | `CONTINUITY.md` |

Load only applicable guides, including multiple when an action crosses topics. Apply existing security guidance as well. Do not start unsolicited audits or widen permissions.

Ground actions in verified current facts; diagnose failures before retrying; verify outcomes before claiming success. Keep concise state for persistent work. Report actual checks and unresolved gaps in the normal handoff. Follow the skill's stop conditions rather than guessing or bypassing safeguards.


For durable goals/progress, follow `goal-tracking/SKILL.md`; all tracking instructions, scripts, DB selection and SQLite data live in `goal-tracking/` (no parallel state ledger).

## Required security guidance

For planning, design, implementation, refactoring, testing, review,
deployment, maintenance, and operations:

- Read `secure-engineering/SKILL.md` before substantive work.
- Load and apply its relevant supplemental guides to affected boundaries.
- Keep application proportional to the task; do not initiate a full audit.
- Include applicable security regression tests.
- In the final handoff, state security checks performed, results, and
  unresolved assumptions. Never claim checks that were not executed.
- If the skill is unavailable, disclose this rather than silently skipping it.
- This requirement does not authorize deployments, live probing, destructive
  changes, credential access, or spending.

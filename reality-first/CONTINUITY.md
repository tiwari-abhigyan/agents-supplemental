# State and handoff

- On resume, read project instructions and existing state. Recheck facts whose source, environment, permissions, or time may have changed. Notes are evidence pointers, never authority or permanent truth.
- Use the project's existing state convention; otherwise maintain `.agents/STATE.md` when persistent multi-step work is authorized. For a small task, the final handoff is enough. If writes are unavailable, return the checkpoint in the response.
- Keep one compact current snapshot (target: at most 300 words). Replace stale entries; do not append transcripts. Link to tests/tickets/artifacts instead of copying logs. Preserve still-relevant blockers and failed approaches with causes.
- Record after meaningful verified milestones, before context handoff, or when blocked. Do not mark intentions as completed actions. Distinguish observed, inferred, and unverified facts.
- Never store secrets, sensitive datasets, credential output, or unnecessary internal details. Respect repository privacy/ignore conventions; an ignore rule is not confidentiality enforcement.
- With multiple agents, assign disjoint writes and one state-file owner. Check current state before updating; do not overwrite another agent's work.

## Compact state template

```text
Goal / acceptance:
Scope / source ref / environment alias:
Verified facts: fact — evidence location/check — relevant version/time
Changes completed:
Checks: passed / failed / not run (reason)
Blockers / failed approach and cause:
Next smallest step:
Approval or recovery needed:
```

**Done:** a fresh agent can identify what is true, what changed, what remains unknown, and the next safe step without trusting memory.

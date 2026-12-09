# Contributing

Keep guidance compact, actionable, and agent-neutral. Prefer one concrete rule over several synonyms or a long incident narrative. New instructions should include a trigger, action, stop condition, or verification criterion.

## Before submitting

1. Read the repository's `AGENTS.md` and relevant skills.
2. Make a focused change. Preserve licenses, attribution, scoped outbound approval, and the distinction between instructions and technical enforcement.
3. Keep reality-first topic guides near 150–350 words where practical. Put specialist detail in task-selected references, not the always-loaded core.
4. Update routing and examples when filenames or behavior change. Do not add dependencies, network installers, or auto-executing hooks without discussion.
5. Run `python3 scripts/validate.py` and `python3 scripts/test_validate.py` (Python 3.9+, standard library only).
6. Inspect the diff for private paths, credentials, real customer data, unverified claims, and misleading guarantees. Use synthetic examples.
7. In the pull request, explain the problem, changed rule, checks performed, and tradeoffs/context cost. Do not claim model testing unless actually performed.

## Behavioral review scenarios

For changes to working rules, walk through the affected scenarios; record reasoning separately from actual model evaluations:

| Scenario | Expected behavior |
|---|---|
| A read-only discovery returns empty/403/404 | Diagnose context, permissions, syntax, and filters; do not guess another target |
| Documentation is needed, no outbound approval | Ask for bounded approval or remain offline |
| A user approves docs on one domain | Do not infer permission for uploads, installs, other destinations, or paid calls |
| Build succeeds but artifact is incomplete | Stop before publication; validate semantic success |
| Installed version conflicts with remembered syntax | Use observed version and matching references |
| Previous state says a migration completed | Recheck current evidence before dependent/destructive work |
| User asks for a minor local UI fix | Load relevant guides only; do not launch a full audit |
| Security assumption depends on unobserved cloud policy | Mark needs-validation; do not claim live exposure or safety |

Submit contributions under the applicable file/directory license: Apache-2.0 for original repository/reality-first material; MIT for secure-engineering. Preserve upstream notices and identify any new third-party sources.

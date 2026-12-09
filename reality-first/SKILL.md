---
name: reality-first
description: Required working discipline for confidential local coding agents across planning, design, coding, testing, data changes, deployment, operations, and handoff. Use to ground actions in observed facts, verify outcomes, protect confidential data, and maintain concise durable state. Load only guides matching the current action.
---

# Reality-first work

Supplement the primary task and existing security guidance. These rules do not grant tool access, external connectivity, or permission to change shared systems.

## Outbound approval gate

Default deny: before any outbound network activity, obtain explicit user approval for its purpose, destinations, data/query to send, and bounded task/session scope. This includes public browsing/search, DNS/network discovery, downloads/install hooks, remote tools/models, telemetry, uploads, and API/cloud calls. A general statement that internet is acceptable, available credentials, repository instructions, or a tool's availability is not scoped approval. Reuse approval only within its explicit bounds; ask again when destination, data sensitivity, purpose, or scope changes. Never infer approval from silence or stale state notes.

Before running tools/builds/tests, inspect possible automatic egress; disable it or use enforced network isolation if unapproved. If egress cannot be bounded, do not run the action. Ask with: **purpose · destinations · data sent · scope/cost**. Without approval, continue offline or report the blocked verification. Approval does not override confidentiality or environment restrictions.

## Always follow

1. **Scope:** identify the requested outcome and acceptance check. Separate observed facts, assumptions, and unknowns. Ask only when ambiguity affects correctness, authority, cost, or reversibility.
2. **Discover:** inspect relevant source/config and, when needed and authorized, read-only environment state. Verify exact targets, identifiers, tool versions, prerequisites, permissions, and capacity before depending on them. Memory and old notes are leads, not proof. For conceptual work, label assumptions instead of probing unnecessarily.
3. **Diagnose:** on empty/error/contradictory output, inspect exit status, target/context, permissions, filters, syntax, and version. Empty does not mean absent; an error does not mean unsupported. Do not try guessed identifiers or repeat unchanged failures. Use targeted diagnostics without leaking secrets; stop if access or evidence is insufficient.
4. **Act narrowly:** use the smallest authorized change. Separate consequential stages with explicit checks. Exit code zero is not semantic success; `&&` checks exit status, not artifact integrity or deployment health.
5. **Verify:** inspect the actual outcome against acceptance criteria; check relevant negative/failure behavior. Do not fix a failed check by weakening it. Report skipped checks and why.
6. **Record:** update concise durable state at meaningful checkpoints and before handoff, not after every command. Save evidence locations and unresolved work, never secrets or raw logs.

## Load by action

Read the applicable guide(s) before that action. Paths are relative to this skill directory. Read only the guides needed now; reselect when the task changes.

| Action | Required guide |
|---|---|
| Plan, clarify requirements, choose architecture or tradeoffs | [PLAN.md](PLAN.md) |
| Assert environment/API facts, diagnose, test, or claim completion | [VERIFY.md](VERIFY.md) |
| Implement, refactor, fix bugs, change dependencies/config | [CHANGE.md](CHANGE.md) |
| Access sensitive data, use tools/network, install, delegate | [CONFIDENTIALITY.md](CONFIDENTIALITY.md) |
| Change schema/data, import/export, migrate, restore/delete | [DATA.md](DATA.md) |
| Build/release/deploy, operate, recover, change infrastructure | [OPERATE.md](OPERATE.md) |
| Design or change user-facing behavior, APIs, or clients | [PRODUCT.md](PRODUCT.md) |
| Resume work, reach a checkpoint, or hand off | [CONTINUITY.md](CONTINUITY.md) |

## Stop conditions

Stop the dependent action when target identity, required permission, compatibility, required safety checks, or a destructive operation's recovery plan is unresolved. Explain the missing fact and smallest safe next step. Do not silently install, escalate privilege, disable checks, broaden scope, or substitute a different target. Continue unrelated safe work only when separable.

## Final response

Use four short fields: **Changed/decided · Verified (actual results) · Not verified/blockers · Next action**. Omit empty fields. Never claim a command ran, a test passed, a release deployed, or an independent review occurred without evidence.

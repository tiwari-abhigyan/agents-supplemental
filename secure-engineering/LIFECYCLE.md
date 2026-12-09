# Lifecycle application

Use the row for the current stage; revisit earlier assumptions when a boundary changes. Keep records in existing design docs, tickets, tests, PRs, or runbooks. Do not create a security bureaucracy for a small change.

## Stage gates

| Stage | Required work when applicable | Exit evidence |
|---|---|---|
| Planning/discovery | Inventory users/operators/tenants, valuable assets, data sensitivity, external inputs, dependencies, abuse incentives, irreversible actions, and operator-owned cost. Define intended authority, retention/deletion promises, availability/recovery targets, and responsibility for hosted controls. | Explicit security acceptance criteria and unresolved assumptions; a named decision owner for material tradeoffs. |
| Architecture/design | Map trust boundaries, identities, privileges, data copies, protocols, sinks, and failure modes. Choose enforcement points, safe defaults, isolation, crypto/key lifecycle, budgets, audit events, and recovery. Threat-model normal, alternate, malicious, and outage paths. | Invariants and representative denial/replay/recovery tests; clear ownership of each control. |
| New implementation | Use secure framework primitives, typed input, authoritative authz, transaction boundaries, scoped secrets, bounded work, and privacy-safe telemetry. Protect internal/admin/debug surfaces too. | Allowed and denied paths tested; no production bypass or embedded secret; enforceable defaults. |
| Mid-build/refactor | Trace all callers and siblings. Preserve semantics across compatibility layers, feature flags, generated clients, schemas, and new/old versions. Do not temporarily remove auth or validation to make migration work. | Tests cover both sides of rollout; invalid transitional states fail closed; intentional contract changes documented. |
| Existing-code adoption | Map the touched subsystem and its real controls before editing. Separate existing debt from regressions. Revalidate prior claims against current source/config; prioritize reachable low-trust, cross-tenant, credential, release, and data-loss boundaries. | Bounded improvement with known exclusions; no unsupported claim that untouched areas were reviewed. |
| Review/verification | Trace source to sink, challenge assumptions, inspect strongest preventing controls, compare alternate paths, and check composition. Use fresh review for high-stakes changes; reserve time for verification rather than only implementation. | Actual test/review results; blocked checks and residual risks explicit. |
| Deployment/release | Review effective environment configuration/IAM/network/secrets and exact artifact digest. Plan schema/data compatibility, canary scope, success/abort signals, owner, and rollback or safe roll-forward. Obtain required approval before shared-state changes. | Approved diff/plan; immutable tested artifact; observed rollout checks and known limits. Source intent alone is not deployed proof. |
| Operations/maintenance | Monitor denials, privilege changes, export/access anomalies, quota/spend, dependency issues, certificate/secret expiry, configuration drift, and restore readiness. Minimize log data and restrict access/retention. | Assigned response/patch/rotation cadence, actionable alerts, and evidence from authorized restore/recovery exercises. |
| Incident response | Follow the owner's incident process: contain with least disruptive reversible action, preserve minimal protected evidence, stop leakage, revoke compromised authority, assess scope, fix root cause, and coordinate communications. Avoid deleting evidence or disclosing secrets. | Authorized containment/recovery, regression tests, timeline, follow-up owners; do not invent incident impact from suspicion. |
| Migration/restore/retirement | Apply current ACLs, tombstones, revocations, quotas, and retention to restored/backfilled data. Remove old routes, identities, credentials, webhooks, workers, domains, storage, and scheduled jobs safely. Check dangling DNS/resources and backup obligations. | No stale authority or unintended data resurrection; documented residual retention and verified decommissioning scope. |

## Small invariant template

Use inline for a small task; use existing project records for larger work:

```text
Scope/stage/ref:
Caller/input -> execution identity -> action/resource -> protected boundary:
Invariant and enforcement point:
Applicable domains and alternate/lifecycle paths:
Source facts vs external assumptions:
Allowed / denied / replay / revoked / concurrent / failure tests:
Results and checks not run (why):
Rollout/monitoring/recovery implications:
Residual work: owner (or unassigned), due date/revisit trigger, resolution evidence:
```

Examples of testable invariants:
- Tenant A cannot read, count, export, cache-hit, subscribe to, or restore tenant B's records.
- Retrying a payment/job produces at most one intended side effect; cancellation stops downstream work.
- Approval binds the final action and arguments; changing the target invalidates approval.
- Revoking membership denies subsequent stream messages and queued actions within the documented revocation window.
- An untrusted PR cannot supply executable content to a privileged release job.

## Verification matrix

Choose relevant cases; do not mechanically run every category:

- **Inputs:** missing/empty/zero/negative/max/over-limit, duplicates, unknown variants, encoding/case/normalization, malformed types, field-name injection, compression/expansion.
- **Principals:** anonymous, wrong user/tenant/environment, reduced role, expired/revoked token, forged peer metadata, stale session, alternate batch/background/admin path.
- **Time/state:** exact expiry, clock skew/timezone, one-time replay, order inversion, deterministic concurrency, disconnect, partial failure, retry/resume, account switch, offline fallback.
- **Lifecycle:** startup/shutdown, credential rotation failure, dependency outage, dual-version migration, restore, rollback, tombstone propagation, revoked/deleted state.
- **Implementation:** unit/property tests for invariants; dummy-tenant integration tests; local browser/emulator checks; locally rendered manifests/policy; bounded fuzz/sanitizer and deterministic race tests where relevant. Mock paid/external systems.
- **Evidence:** record command, fixture, relevant versions/config, limits, and actual result. Distinguish static review, executed test, not run, and owner-observed deployment fact. Passing scanners, schema validators, or a happy-path suite does not prove security.

## Prioritization and handoff

For existing code, inspect security TODO/FIXME/HACK markers, hidden routes/parameters, experimental or legacy paths, reverted fixes, and relevant secret history within scope. Verify production cannot use test/example/seed credentials. Removing a committed secret does not revoke it; arrange authorized rotation without printing the value. Treat these signals as investigation leads, not automatic findings.

Do not block unrelated low-risk work for speculative concerns. Do not approve a release as safe when a required boundary is demonstrably broken or a decisive acceptance criterion remains unverified: explain the blocker and request an authorized owner decision. Only an authorized owner accepts residual risk; record scope, compensating controls, expiry/revisit trigger, and validation plan. Do not fabricate owner approval.

Track gaps by stable surface/boundary/root-cause identity, not just line number. Revisit when source, dependencies, identity, topology, policy, or lifecycle behavior changes. A prior rejection suppresses only the unchanged failed claim; previous deferred/out-of-scope work is not coverage. For larger tasks, delegate bounded domains with separate write ownership, reserve verification budget, consolidate duplicate causes, and record incomplete work rather than silently dropping it.

End with a proportionate handoff: what changed, what was verified, what remains unknown, and what the operator must do. Formal exhaustive coverage ledgers and reports are opt-in audit work, not routine deliverables.

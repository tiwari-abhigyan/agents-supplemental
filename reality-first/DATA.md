# Data and migration correctness

- Verify target environment/store, schema version, ownership, affected rows/objects, and intended invariants. Preview scope read-only with minimal sensitive output.
- Specify units, precision, null/default semantics, uniqueness, tenant boundaries, and permitted transitions. Use constraints/transactions where correctness depends on atomicity.
- Make retries and resumes safe: scoped idempotency keys, progress checkpoints, duplicate handling, and conflict/version checks. Define partial-failure compensation explicitly.
- Plan old/new reader-writer compatibility, backfill, mixed-version rollout, and validation. Prefer staged additive changes before removals when appropriate.
- Before destructive changes, obtain required approval and verify usable recovery—not merely that a backup filename exists. A data rollback may need restore or roll-forward rather than a reverse migration.
- Test with synthetic representative data, including malformed/duplicate/boundary values and interruption. Check postconditions such as counts, constraints, ownership, and consistency; totals alone may hide incorrect records.
- Preserve authorization, retention, deletion, and revocation across exports, caches, queues, backups, and restore. Protect temporary files and clean them according to policy.

**Done:** intended invariants hold; migration scope, results, recovery limits, and unresolved checks are explicit.

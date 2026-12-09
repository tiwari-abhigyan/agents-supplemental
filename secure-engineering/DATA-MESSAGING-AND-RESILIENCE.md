# Data, business state, messaging, and resilience

Follow a protected record or action through every copy, consumer, retry, and recovery path. Apply per-item and aggregate limits together.

## Data isolation and lifecycle

- Bind every read/write/delete/list/count/bulk query and relation traversal to authenticated tenant/owner/current policy. Check raw/unscoped/service clients, joins, views, aggregates, transactions, admin paths, migrations, and background jobs against ORM/RLS rules. Fail closed on missing context; request body tenant fields do not establish identity.
- Include tenant/environment and relevant authorization context in database uniqueness, dedup IDs, cache/search keys, object paths, and temporary resources. Prevent namespace collisions and ambiguous composite-key construction.
- Authorize blob/attachment/version/shared/signed references at issuance and consumption as required by the policy; bind exact resource, operation, audience, tenant, expiry, and ACL-change/revocation behavior. Document unavoidable bearer-link revocation windows.
- Trace primary storage → cache/index/embedding/thumbnail/preview/RSS → analytics/logs/traces → events/exports → replicas/backups. Enforce ACL and lifecycle at retrieval, not just ingestion; invalidate derived copies after ownership/membership/ACL changes.
- Minimize sensitive data and secret logging. Restrict diagnostics, support snapshots, exports, replicas, keys, and restore environments to intended readers with appropriate retention. Private/draft/deleted/history fields need explicit export policy and authorized final download.
- Imports/archives/restores are untrusted: validate schema, ownership, destinations, overwrite authority, uniqueness, and per-item permissions. Previous provenance does not authorize new writes.
- Migrations must backfill owner/ACL/lifecycle fields safely, avoid ID collisions, and preserve policy during dual read/write, partial rollout, resume, and rollback. Do not interpret missing ownership as public access.
- Define deletion/retention/revocation guarantees and propagation windows. Apply tombstones to direct lookup, links, search, subscriptions, jobs, retries, and restore. Prevent queued work or identifier reuse from recreating deleted data or reviving revoked memberships/credentials; reapply changes made after a backup snapshot.
- Prevent confidential existence/role/status oracles via counts, hidden-field sorting/filtering, unique errors, timing, notification, and reset/invite behavior where the predicate is actually private. Public account existence and generic timing variation are not automatically security defects.

## Business workflows

- Write legal transitions and invariants for payments, credits, approval, provisioning, sharing, cancellation, and recovery. Reject skipped/reversed/completed/replayed transitions and unauthorized field overrides, including alternate API/batch/import routes.
- Use exact numeric representations appropriate to the domain; enforce units, sign, zero/max, overflow, precision, and coercion rules. Never trust client totals, prices, permissions, or balances as authoritative.
- Make check-and-act atomic with database constraints/transactions/appropriate locking. Bind idempotency to principal, operation, and normalized intent; do not allow key collision across tenants or reuse for mutated arguments.
- Handle partial multi-step failure through atomic commit or explicit compensation that still respects current authorization. Define expiry, clock skew, scheduling/rate-window boundaries, and what happens during dependency outages or migration.
- Confirm irreversible/high-impact actions against final principal/action/resource/amount/batch/expiry; revalidate after changes and before side effects. Authorization alone does not establish informed intent.

## RPC, schemas, brokers, and events

- Map producer → broker/transport → gateway → consumer → store. At each hop record authenticated peer, application principal, authoritative tenant/resource fields, validation, and side effect. An internal network or a schema-valid body is not authentication.
- Make framing/length/compression/encoding/numeric-width/duplicate/unknown-field/envelope precedence consistent across custom/generated parsers, language bindings, and schema versions. Reject unknown unions/enums or missing discriminators safely; default/zero values must not grant privilege.
- Bind channel/mTLS/workload/broker identity to claimed user/tenant and message type. Do not let the body declare itself an admin/provider/migration event or override authenticated envelope scope. Authenticate webhooks over the intended bytes with source/audience/freshness/replay binding.
- Apply interceptors/authz to unary and streaming methods, per-message resource changes, reflection/health, gateway-transcoded, legacy, and compatibility routes. Revalidate subscriptions/long-lived streams when permissions or tokens change.
- Scope topic/routing key/wildcard/consumer group/partition/reply/dead-letter access by tenant and intended producer/consumer. Error queues and diagnostics need the same data protections as normal delivery.
- Bind pending replies/cancellations/acks to authenticated peer, tenant, operation, request identity, and lifecycle; prevent stale/reused/cross-tenant correlation IDs from satisfying another request.
- Document real delivery semantics: retry, ordering, acknowledgement, deduplication, durability, and transaction boundaries. Use inbox/outbox or equivalent guarantees where needed; dedup before side effect, ack after durable acceptance, tolerate redelivery, and reject stale sequence/version/tombstone state.
- Multi-consumer transitions must commit atomically where required or compensate safely. Replay, dead-letter, restore, and migration paths cannot bypass current validation or authority.

## Availability, quotas, and operator spend

- For each input map accepted size/cardinality/depth → work before auth → expansion/fan-out → shared pools → retained state → cleanup/recovery. Bound both individual objects and aggregate tenant/process/system work; place cheap gates before expensive parsing/crypto/downstream work where possible.
- Limit regex/evaluation/recursion/graph/template complexity; decompression and sparse/aliased/nested representation expansion; image/font/document dimensions; query depth/joins/filters/sorts/pagination/batching; external/model calls. Enforce bounds after every expansion, not just compressed transfer size.
- Bound buffering, out-of-order streams, uploads, sessions, cache keys, metric labels, logs, subscriptions, pending jobs, connections, and disk. TTL/eviction must be effective under cardinality growth. Clean sockets/files/cursors/timers/subprocesses/temp state on error/cancel/disconnect.
- Propagate deadlines and cancellation into database/model/network/worker work. A returned timeout is not cancellation; detached work still consumes shared resources and money.
- Charge work to an authoritative identity/budget, not spoofable IP/route/key prefix/task ID. Account atomically for distributed races, retries, resets, reconnect, and account switching; enforce per-action/request/tenant caps and operator spend ceilings as appropriate.
- Use fair queue/concurrency/pool limits; avoid holding locks/slots across unbounded I/O or callbacks. Contain untrusted panics/fatal assertions/aborts/exceptions/deadlocks to the smallest worker boundary; assess supervisor/restart blast radius.
- Bound retries with deadlines/ceilings/backoff/jitter and circuit breaking; deduplicate repeated side effects. Quarantine poison records and prevent head-of-line starvation. Restart/restore/cleanup must not recreate unbounded work or repeatedly load the same fatal input.

## Minimal checks

Use two dummy tenants and small in-memory/local transports. Test direct/bulk/count/export/restore isolation, ACL changes, tombstone propagation, stale caches/jobs, numeric extremes, duplicate/reordered messages, ack/commit interruption, wrong peer/envelope identity, stream revocation, deterministic races, and cancellation cleanup. Compare the same fixture across schema versions.

For cost use mocked external calls, small growth points, counters, and complexity analysis with strict limits—not saturation or load against shared systems. A missing limiter is not a confirmed availability issue without a reachable input-to-shared-impact path. Unknown broker ACLs/delivery guarantees, upstream limits, autoscaling, replica lag, or backup retention remain explicit validation needs.

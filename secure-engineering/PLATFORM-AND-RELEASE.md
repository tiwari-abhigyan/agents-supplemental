# Platform, supply chain, release, and operations

Apply to IaC, IAM, cloud/serverless/edge, containers, CI, package/build systems, distribution, plugins, and updates. Combine with data and HTTP guides for storage or ingress semantics.

## Cloud and runtime authority

- Map each workload identity to specific operations/resources/tenants. Use least privilege and short-lived scoped credentials where possible; bind role assumption, external IDs, token exchange/federation, and resource policies to intended account/audience/repository/namespace/workload. Cloud IAM does not replace application authorization on user-selected resources.
- Do not derive application identity from unverified request tags, labels, account IDs, metadata, or forwarded headers. Policy selectors are trustworthy only if less-trusted actors cannot set them to gain authority.
- Inventory external ports, peers, service identities, secret mounts, and cloud resources for each maintained environment. Protect admin/debug/metrics/health/node/control-plane endpoints according to their data/actions, and check alternate ports/legacy routes bypassing ingress or mesh.
- Restrict access to metadata endpoints, internal services, control-plane/runtime sockets, and workload credentials; coordinate URL-fetch controls with real egress policy. Verify metadata-version/network controls rather than assuming cloud defaults.
- Minimize container privilege/capabilities, host namespaces/paths/devices, service-account tokens, writable filesystems, and host access; use appropriate runtime isolation. Review admission and network-policy attachment across controllers/jobs/upgrades/restore, not only a base deployment.
- Render effective config after chart defaults, overlays, env/CLI precedence, flags, region differences, and sidecar injection. Missing auth/TLS/tenant/secret configuration should fail safely; no dev credential or bypass in production. Handle startup/readiness/reconnect/rotation/outage without identity downgrade.
- Keep secret values out of process arguments, broad environment/volumes, logs/crashes, discovery, build output, and APIs. References to secret names are not disclosures. Rotation/revocation must reach cached clients and pooled connections.
- Bind object/signed URLs to allowed operation, object/version/namespace, audience where relevant, and expiry; authorize list/version/write as well as read. Authenticate provider events by verified envelope/source/account/region/topic/subscription and replay state, not self-declared body identity.
- For edge/serverless versus origin fallback, compare runtime APIs, secrets, filesystem/isolation, tenant policy, and caching. Fallback must not broaden authority or expose private responses.

## Dependencies and build inputs

- Resolve packages from intended namespaces/registries with explicit source precedence; prevent unintended public fallback. Pin reviewed immutable versions/digests, lockfiles, checksums, CI actions, images, submodules, downloaded tools, remote includes, and generators. Review first install, updates, alternate platforms/build files, and transitive dependencies.
- Track dependency advisories and patch ownership/cadence; inspect reachability and shipped versions before claiming exploitability. A vulnerable package listing still warrants triage even when not a confirmed product vulnerability.
- Treat schemas, codegen, localization, docs snippets, vendored archives, binary assets, and generated output as build inputs with provenance/review. Reproducibility helps detect changes but does not establish authenticity.
- Minimize build/package context and verify produced archives/images do not contain .env, keys, private source/metadata, uploads, local config, or sensitive fixtures. Ignore rules are not evidence until the built artifact is checked.

## CI trust boundaries

- Treat workflow configuration as authorization code. For each trigger (fork/PR/comment/dependency bot/external event), identify whose code is checked out/executed, secrets/tokens available, runner isolation, approval/environment protection, and publish/deploy permissions. Keep untrusted code away from privileged tokens and trusted persistent runners.
- Never interpolate attacker-controlled branches, commit/issue text, matrix values, artifact names, or generated output into shell expressions or privileged paths. Use explicit data channels, typed validation, and scoped permissions.
- Separate caches/workspaces/artifacts by producer trust and environment. A protected job must not execute or promote an untrusted job's output based solely on a name/cache key. Validate producer identity and immutable digest, including persisted channels and reusable workflows.
- Narrow automation identity by operation/repository/environment/duration. Review failure, retry, and manual-dispatch paths as carefully as normal builds. Hosted branch protection or environment approvals must be observed or marked unknown, not inferred.

## Release, signing, update, and plugin chain

- Bind source identity → resolved inputs → worker → tested artifact → signature/attestation → promotion → installed bytes to the same immutable identity. Repacking, multi-architecture merge, copying, or tag changes need new verified binding; do not re-resolve mutable names during promotion.
- Verify signatures against an independently trusted root and policy: repository/workflow/branch/environment/key role/threshold as required, not just cryptographic validity. A checksum from the same untrusted download location is not independent authenticity. Plan key rotation, expiry, revocation, and missing-attestation failure behavior.
- Update metadata must authenticate product, platform, version/channel, target path, expiry, and rollback policy as well as payload bytes. Bind metadata/payload to one transaction; install atomically and recover safely after interruption. Handle partial platform releases, registry outages, and revoked keys.
- Plugins/extensions require publisher identity, package authenticity, capability limits, and checks before installation hooks run. Updates cannot silently expand authority. Deliberately loading one's own same-user plugin is not automatically a privilege violation.

## Operate and evolve

- Before authorized deploys: inspect plan/diff and final rendered objects, target account/environment, destructive operations, secret handling, migration compatibility, artifact digest, health/security signals, and recovery strategy. Prefer narrow staged changes and retain approval evidence in existing systems.
- Monitor IAM/network/config drift, expiring credentials/certificates, sensitive admin actions, new public routes, artifact identity, dependency changes, and anomalous spend. Set alert owners and escalation, not just dashboards. Restrict and redact audit logs; define retention and tamper protection proportional to stakes.
- Exercise backup restore, secret rotation, failover, and rollback only in authorized environments with appropriate data isolation. Rollback must not restore known-vulnerable artifacts, revoked credentials, stale ACLs, or disabled security defaults; choose safe roll-forward when necessary.
- Local rendering/policy tests establish source intent, not live attachment/reachability. Use approved read-only owner observations for deployed IAM, firewall, admission, runner, registry, signing, and drift facts. Never probe production or publish a test release to validate a suspicion.

## Minimal checks

Use dummy identities and local policy/config evaluation to test wrong account/audience/namespace, untrusted label selection, dev-overlay precedence, missing/expired secrets, bypass listeners, untrusted workflow events, cache/artifact substitution, incorrect attestation identity, stale update metadata, and interrupted installation. No real registry publication, signing operation, cloud mutation, or paid quota is needed for these fixtures.

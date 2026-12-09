# Release and operations

- Verify exact account/environment/region/namespace/host, tool versions, privileges, capacity, dependencies, and active configuration before acting. Do not assume defaults or infer deployed state solely from source.
- Inspect the final plan/diff and immutable artifact identity. Confirm tests refer to those bytes and configuration. Keep build, artifact validation, publication, deployment, and health verification as distinct gates.
- Obtain required approval for shared-state changes, costs, release, credential/IAM changes, or destructive work. Use the smallest rollout scope and scoped identity.
- Define success/abort signals, monitoring interval, owner, and recovery before deployment. Check readiness and representative behavior, not only process existence or command exit status.
- Bound requests, retries, concurrency, and resource/spend usage. Propagate timeouts/cancellation; inspect state before retrying uncertain mutations. Do not run load/failure experiments on shared services without separate authorization.
- After changes, compare observed health/config/version with intent. Watch relevant logs/metrics without exporting secrets. Roll back or roll forward safely when gates fail; do not resurrect revoked authority or incompatible data.
- For incidents, separate facts from hypotheses; contain narrowly, preserve protected evidence, escalate, and verify recovery. Do not improvise destructive cleanup.

**Done:** actual target/result, health observations, recovery status, and any unobserved deployment facts are recorded.

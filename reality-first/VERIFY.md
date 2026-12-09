# Evidence and diagnosis

- Whenever uncertain about a fact affecting correctness or safety, verify before relying on it—even if the uncertainty seems small. Use current source, installed-tool help, and version-matched documentation; if insufficient, request scoped user approval before consulting official online docs or primary references. Do not invent identifiers, flags, APIs, packages, or results.
- Public documentation browsing/search requires the outbound approval gate in SKILL.md, even for non-confidential queries. After approval, use only its permitted destinations and data. Match product/version/platform and retain the relevant URL plus version/date when material. Search snippets and community answers are leads, not authoritative proof; cross-check against primary sources or bounded local tests. If unresolved or browsing is unavailable, mark the fact unverified and stop dependent consequential actions.
- Before a command, know its target, expected output, possible side effects, and success check. Read-only calls can still expose data or incur cost.
- On failure/empty output, check exit status/stderr, active account/environment/directory, credentials' scope (not values), filters/pagination, syntax, and version. Diagnose before changing hypotheses; use one discriminating check at a time.
- Debug/verbose output may contain tokens and request bodies. Prefer redacted targeted diagnostics; never dump the environment or credentials.
- A timeout may leave remote work running. Inspect operation state before retrying a mutation; retries must not duplicate effects.
- Verify artifacts by expected type/content, completeness, and trusted digest/signature where relevant—not existence or nonzero size alone. Validate before extracting, executing, publishing, or deploying.
- Choose narrow tests: normal behavior plus relevant invalid input, wrong permission, edge, retry, cancellation, and failure cases. Record exact checks and actual outcomes. Static review is not runtime validation.
- When evidence contradicts memory or prior state, reconcile scope/version/time before choosing which is current. Stop unproductive retries and report the blocker.

**Done:** evidence supports the precise claim; limits are explicit. Example: “Config validated locally; deployed attachment not observed,” not “deployment verified.”

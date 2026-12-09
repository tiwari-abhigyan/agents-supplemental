# Coverage and adaptation notes

## Provenance

Adapted from `skills/security-audit/` in [Cloudflare's security-audit-skill](https://github.com/cloudflare/security-audit-skill), described by its README as the single-repository starting point for Cloudflare's vulnerability discovery harness. The original audit package is not bundled here; this adaptation was made from a local source snapshot without a recorded upstream commit. Original copyright: © 2025–2026 Cloudflare, Inc.; MIT license reproduced in [LICENSE](LICENSE). This lifecycle adaptation is not an official Cloudflare endorsement or standard.

This is a semantic compaction of the key security controls and evidence principles, not a verbatim replacement for the audit prompts. Stage gates, routine-engineering execution mode, operational maintenance, incident response, and retirement guidance are lifecycle adaptations. This repository distributes the lifecycle adaptation, not the original audit files or validators.

## Source-to-control map

Paths in the first column are source filenames within the original `security-audit` directory, not runtime dependencies. The complete new directory can be installed alone.

| Original source | Retained subjects | New location |
|---|---|---|
| `SKILL.md` | Real boundaries, minimal fixes, source visibility, bounded evidence, no speculative severity, scope/approval, independent review, prior-source revalidation, safe execution and delegation | SKILL; LIFECYCLE |
| `RECONNAISSANCE.md` | Product/principals/authority, entry→sink maps, deployment/build visibility, relevant domain selection, prior gaps, explicit scope and evidence | SKILL working loop; LIFECYCLE template and handoff |
| `HUNTING.md` | Trace invariants, strongest controls, sibling/error/lifecycle paths, sad inputs, narrow checks, variant/root-cause search, deduplication, incomplete coverage, isolation | SKILL; LIFECYCLE verification and prioritization |
| `VALIDATION-AND-REPORTING.md` | Refute claims, separate confirmed/blocked/rejected/hardening, exact trace/input/result/conditions, honest impact, independent high-stakes review, proportionate handoff | SKILL evidence discipline; LIFECYCLE |
| `ATTACK-CLASSES.md`: injection; access control; resources/files; crypto/secrets | Direct and stored/second-order sinks, key/metadata injection, correct per-resource/per-item permission, SSRF/DNS/redirects, traversal/archives/deserialization/TOCTOU, random/key/nonce/MAC/error discipline | SKILL always-on controls; WEB; DATA; SPECIALIZED |
| `ATTACK-CLASSES.md`: business logic; feature abuse/leakage | State machines, race/atomicity, numeric/time/defaults, export/import, hidden-field/search/enumeration oracles, preview/cache, notification URL fetches | DATA; WEB; SKILL |
| `ATTACK-CLASSES.md`: chained boundaries; wildcard; obvious things | Guarantee mismatches, second-order use, capability growth, revoke/check-use windows, rollback, odd/legacy/experimental paths and feature composition, hidden routes, secrets/history, debug/test defaults, pinning, dynamic evaluation, headers/TLS/errors | SKILL; LIFECYCLE; WEB; PLATFORM; note below |
| `WEB-PROTOCOL-AND-AUTH.md` | Framing/desync, poisoning/deception, host/forwarding/header trust; CSRF/session/cookies; JWT/OAuth/OIDC/SAML; MFA/step-up/WebAuthn/link/recovery; API keys/mTLS/certificate lifecycle | WEB |
| `CLIENT-SIDE.md` | DOM XSS/clobbering/prototype gadget paths; message/CORS/WebSocket trust; service-worker ownership/scope/cache; storage/broadcast/account lifecycle; XS-Leaks/opener/framing/navigation | WEB |
| `CLOUD-AND-DEPLOYMENT.md` | IAM/federation/metadata identity; ingress/mesh/metadata reachability; host capabilities/admission/selectors; overlays/secrets/renewal; objects/provider events/edge fallback | PLATFORM |
| `SUPPLY-CHAIN-AND-RELEASE.md` | Dependency namespace/mutable inputs/codegen/build context; CI privilege/interpolation/cache/artifact/identity; digest-bound promotion, signing policy, authenticated rollback/update, plugin authority | PLATFORM |
| `DATA-ISOLATION-AND-LIFECYCLE.md` | Tenant enforcement/key collisions/query-policy disagreement/blob scope; derived ACLs/logs/oracles; export/import/migration/backup boundaries; deletion/revocation/retention/restore | DATA |
| `PROTOCOLS-RPC-AND-MESSAGING.md` | Framing/canonicalization/defaults/envelopes; all-method/peer/per-item/correlation auth; topics/dead-letter/control messages; dedup/order/ack-commit/partial transitions | DATA |
| `RESOURCE-EXHAUSTION-AND-AVAILABILITY.md` | Computational/decompression/query amplification; buffer/handle/detached-work accumulation; pre-auth work/quota/fairness; fatal/deadlock/retry/poison-record/recovery | DATA |
| `AI-AND-LLM.md` | Indirect context injection/bleed/memory/provenance; tool sinks/deputy/intent/schema/loops; delegation/MCP identity/metadata; output/context disclosure | SPECIALIZED: AI |
| `DESKTOP-MOBILE-AND-LOCAL-IPC.md` | Links/handoff/file intents; bridge navigation/capabilities/file access; peer/principal/exported component/channel lifecycle; helpers/install/files/secrets; account/device/presence lifecycle | SPECIALIZED: desktop/mobile |
| `MEMORY-SAFETY-AND-BINARY.md` | Bounds/arithmetic/units/uninitialized bytes; lifetimes/types/refcount/races/locks; FFI ownership/layout/unwind/threads; search paths/map identity/binary metadata/JIT/unload; user-copy/object dispatch/privileged authority | SPECIALIZED: native |

Short names above: WEB = WEB-AND-CLIENT.md; PLATFORM = PLATFORM-AND-RELEASE.md; DATA = DATA-MESSAGING-AND-RESILIENCE.md; SPECIALIZED = SPECIALIZED-RUNTIMES.md.

When adopting existing code, also inspect security TODO/FIXME/HACK markers, undocumented routes/parameters, reverted security fixes, and relevant secret history if within scope. A removed committed secret may still need rotation; do not print its value or treat deleting the file as revocation. Test/example/seed credentials must not work in production. These are investigation leads, not automatic findings.

## Deliberately not copied into everyday work

- Six mandatory audit phases, four fixed reconnaissance agents, hunter/critic waves, profile-specific budget arithmetic, canonical coverage IDs, JSON verdict schemas, and mandatory report files are **audit orchestration**, not product controls. Use the untouched original skill for formal comprehensive audits; do not claim schema compatibility for the lightweight lifecycle template.
- Routine development may modify the requested source and use approved normal tooling. The original audit is source-read-only and prohibits dependency fetching and live operations. Adversarial checks retain strict isolation; separately authorized deployment/ops follows production change control, never implicit permission from a skill.
- Exact artifact-promotion machinery is not reimplemented here. Formal retained audit evidence must follow the original full descriptor-based protocol; missing capabilities block that evidence. Lightweight handoffs must not smuggle untrusted scratch files into trusted artifacts.
- Preventive hardening is legitimate implementation work even without an exploit. The original evidence bar still governs calling something a confirmed vulnerability; release acceptance criteria can be stricter than that bar.
- Independent review is requested proportionally for engineering work and disclosed if absent. It remains mandatory under the original formal-audit workflow. A single-agent task must not pretend to provide independent verification.

Compaction preserves the domain families and key conditions, not an assurance of exhaustive coverage of any future product. Add product-specific invariants and emerging attack classes when the actual architecture requires them.

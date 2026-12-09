# Web, identity, and client controls

Read relevant sections when implementing endpoints, proxies, authentication, SPAs, extensions, service workers, or browser-facing rendering. For native webview authority also read SPECIALIZED-RUNTIMES.md.

## HTTP and cache

- Make front-end proxy, gateway, router, and backend agree on request framing: duplicate Content-Length, Transfer-Encoding, H2/H3 downgrade, connection headers, case/whitespace, and CR/LF. Reject ambiguous input; compare both components' exact interpretation with small local fixtures.
- Derive host, scheme, client address, tenant routing, and absolute/reset/callback URLs only from validated configuration or trusted ingress metadata. Strip client-supplied forwarded/identity headers at ingress and prevent direct bypass to the backend.
- Key caches on every response-changing security dimension: identity/tenant/authorization, relevant cookies/headers/query, host, and normalized route. Do not cache private responses as public. Align edge/static suffix/path-parameter routing with application routing; review unkeyed response variants, cache deception, and poisoning.
- Reject control-character/header injection at response sinks, including Location, Set-Cookie, and CSP; verify framework behavior rather than duplicating assumptions. Limit redirect schemes/destinations explicitly.

## Credentials and authentication lifecycle

For each credential follow issue → store → transmit → consume → refresh → rotate/revoke. Compare API, UI, batch, websocket, legacy, recovery, retry, and account-switch paths.

- **Sessions/CSRF:** rotate session identity on login/account/privilege/MFA/impersonation transitions. Enforce logout, reset, disable, and revocation policy across refresh tokens, signed cookies, caches, and sockets. Scope cookies narrowly; use Secure, HttpOnly where JS access is unnecessary, and suitable SameSite. For ambient-cookie mutations (including login, multipart, method override, legacy routes), require effective CSRF binding or strict origin validation; do not rely on CORS alone or assume SameSite covers every context.
- **JWT:** verify signature before use; pin allowed algorithms and trusted keys. Bind issuer, audience, expiry/not-before, intended token type/principal/resource. Treat kid/jku/x5u and duplicate fields as untrusted selectors; never trust decode-only claims or a valid token meant for another service.
- **OAuth/OIDC:** implement controls appropriate to the component's role. Authorization servers enforce redirect ownership/exact registration and code/client binding. Clients bind state to initiating session/provider, use PKCE where applicable, and verify ID-token signature/issuer/audience/nonce. Apply the same checks to retries, native callbacks, and linking.
- **SAML:** consume the exact signed element; reject unsigned/fallback/wrapping ambiguity. Use safe XML parsing and correct canonicalization; enforce validity, audience/recipient, request correlation, and replay state.
- **MFA/step-up:** require intended prior assurance for enrollment/replacement/disable, recovery codes, trusted devices, and fallback login. Bind fresh challenges to principal/session, assurance target, operation/resource where required, expiry, and one-time completion. Alternate API/batch/recovery routes cannot downgrade assurance.
- **Passkeys/WebAuthn:** use maintained verification libraries. Registration/authentication bind challenge, RP ID, expected origin, credential/account/userHandle, allowed algorithm, signature as applicable, and required user presence/verification to the session. Apply counter policy deliberately; do not assume every synced passkey has a monotonic counter.
- **Linking/recovery:** prove current account authority and ownership of the new identity; require policy-defined step-up. Bind email/phone/device/IdP/passkey/invite/link callbacks to initiating account/provider/session/action. Use random, scoped, expiring, single-use recovery tokens, safe delivery URLs, appropriate rate/accounting controls, and explicit prior-token/session invalidation. Recovery must not silently become the weakest login path.
- **API keys:** distinguish publishable identifiers from secrets; verify full secret, enforce tenant/resource/action/environment scopes server-side, and support rotation/revocation including cached clients. Never let request fields override key scope or transport secrets in URLs/client bundles.
- **mTLS:** verify chain, intended trust domain, validity and usage, then map verified identity to application authority. Proxy-terminated identity is valid only from an authenticated/restricted proxy that strips incoming copies. Certificate outage/renewal failure must not silently fall back to anonymous/weaker auth; handle revoked long-lived connections explicitly.

## Browser rendering and object state

- Trace URL fragments/query, referrer, window.name, messages, server data, storage, and document state to HTML/Markdown/template/URL/command sinks. Prefer text APIs and framework escaping. Sanitize required rich content with a maintained context-appropriate sanitizer; constrain auto-loaded remote resources. CSP is defense in depth, not a replacement for safe sinks.
- Avoid DOM clobbering: do not trust implicit named globals/form properties or attacker-controlled id/name attributes for configuration/security decisions.
- Validate nested keys and use safe object/map structures for deep merge/path assignment; reject prototype-affecting keys where relevant. Review downstream gadgets as well as the write; JSON parsing alone is not proof of prototype pollution.
- Limit navigation to allowed schemes/destinations; isolate popups/openers when trust changes. Use frame-ancestors or appropriate framing controls for sensitive actions; account for supported browsers and explicit opener retention.

## Cross-origin channels

- `postMessage`: exact origin allowlist and expected event.source where relevant; validate shape and authorize the action. Send sensitive messages to a specific target origin, not `*`.
- WebSockets: validate Origin or channel-specific credentials for ambient-cookie upgrades; authorize each message/resource and respond to revocation, not merely connection establishment.
- CORS: allow only intended origins/credentials/methods. Avoid reflected origins and substring/suffix/regex mistakes. A wildcard plus credentials is browser-rejected, not by itself a demonstrated leak.
- Protect confidential cross-origin state from load/error, timing, size, redirect, cache, frame, and opener oracles where meaningful. Evaluate actual cookie, SOP, CSP, COOP/CORP, framing, and noopener behavior; identify the specific secret predicate, not generic timing variance.

## Persistence and lifecycle

- Service-worker script URL, MIME, imports, updates, and Service-Worker-Allowed scope must remain under intended ownership. Do not let uploaded/user-controlled content become privileged worker code.
- Scope Cache Storage, IndexedDB, local/session storage, extension storage, prompt/UI caches, and worker fetch routes to account/tenant/auth state. Exclude sensitive responses where isolation cannot be maintained; clear or invalidate on logout/account switch/revocation.
- Review offline/navigation/error fallback, stale tabs, worker updates, shared workers, BroadcastChannel, and storage events: origin-wide persistence is not session isolation. Bind commands and state updates to the current identity so stale contexts cannot restore old authority.
- Never treat a client-side permission check as the server's boundary. Keep secrets out of shipped bundles/source maps and scope extension permissions/host access to actual need.

## Minimal checks

Use local dummy accounts/origins to test foreign-tenant requests, cross-site mutations, incorrect issuer/audience/state/origin, stale/replayed challenges, revoked sessions, altered recovery/link targets, personalized cache variants, hostile message sources, account switch/offline/stale-tab behavior, and unsafe rendering inputs. For protocol differentials compare identical bytes across both parsers.

Unknown deployed headers, IdP policy, proxy/cache configuration, extension permissions, or browser versions are explicit validation gaps. Missing flags alone are hardening unless the actual accepted request or disclosure crosses a boundary.

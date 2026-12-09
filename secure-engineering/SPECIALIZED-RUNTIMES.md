# Specialized runtimes

Read only the sections matching actual boundaries. Ordinary input, identity, data, supply-chain, and availability controls still apply.

## AI, LLM, agents, and MCP

Map execution identities, capabilities, writable context/memory sources, and output destinations. Work backward from side-effecting tools through dispatcher → schema → approval → model context → retrieval → ingestion.

- Treat retrieved pages/files/issues/email, tool responses/descriptions, model output, summaries, and persistent memory as untrusted. Keep provenance and roles typed through serialization; caller-controlled role text cannot become system policy. Prompt guardrails are not authorization.
- Scope conversations, embeddings, retrieval queries, prompt caches, batches, and memory to tenant/principal/ACL at query time. Control memory create/update/merge/delete, retain provenance, and prevent low-trust observations from becoming durable privileged instructions. Revalidate access after ACL or lifecycle changes.
- Tool handlers must independently validate normalized values and authorize the requesting principal on the final resource, even when execution uses a service credential. Structured output only constrains shape; it does not make paths, URLs, queries, or commands safe.
- Separately enforce **intent binding**: a permitted action induced by untrusted context can still be unrequested. Bind explicit request/approval to normalized tool name, complete arguments, requester, target, amount, batch members, expiry, and one-time execution. Changed arguments, resumed sessions, retries, or new model turns cannot reuse approval for a different/duplicate effect.
- Keep schema and dispatcher interpretation identical: aliases, extra/duplicate fields, nested free-form objects, coercions, defaults, and ranges. Revalidate at the resource/sink boundary.
- Delegate minimum context, capabilities, credentials, audience, and tenant scope to tools/subagents/MCP peers. Treat returned data as untrusted. Bind tool namespace/resource URI/call ID/result to authenticated server connection and outstanding request; handle name collision and reconnect without identity substitution.
- MCP metadata/prompts/schemas may describe tools but cannot grant capabilities or change deterministic policy. Model-selected server/tool aliases must resolve through a trusted scoped registry.
- Bound loops, tool calls, token/context/output sizes, downstream spend, queues, and retry duration; propagate cancellation and idempotency. Confirm before externally consequential actions as policy requires.
- Minimize private context; never put access-granting secrets or another principal's data into a context the caller can extract. Encode/sanitize generated HTML/Markdown/URLs and remote resources at output sinks. Generic prompt disclosure is not automatically a data-boundary breach.
- Check direct, queued, batch, retry, resume, and delegated paths. Use mocked models/tools and dummy tenants to test hostile context, poisoned memory, changed approvals, foreign server results, wrong scope, and loop budgets deterministically. If a claim depends on actual model/provider behavior, record that separate validation gap; prompt injection text alone is not a confirmed vulnerability.

## Desktop, mobile, webviews, local IPC

Enumerate processes, components, URI schemes, file associations, IPC channels, webview origins, helpers, privileges, and callers. Distinguish another app/user, sandboxed child, remote content, and untrusted documents from intended same-user authority.

- Deep links/custom schemes and OAuth/SSO/magic-link/invite/pairing/payment callbacks require exact normalized scheme/host/path policy and session/app/account/provider/operation/expiry/one-time binding. Handle duplicate fields, stale links, other installed apps, and multi-profile routing.
- File-open/share/drag-drop/clipboard/notification/intent entry points are untrusted. Validate content type and target, authenticate sender where applicable, and bind user intent before privileged action.
- Native bridge origin checks apply at call time and after every navigation/redirect/subframe/popup/error/fallback—not only initial load or URL prefix. Restrict methods and final file/command/resource selectors; independently authorize in the helper. Do not expose general shell/filesystem/credential APIs to web content.
- Configure webview local-file/universal access, mixed content, custom protocols, remote debugging, and sandbox separation to prevent origin joining. Combine with browser rendering, messaging, and storage controls.
- IPC peer authentication uses OS credentials, verified code identity, protected capabilities, or channel ownership—not claimed sender fields, process names, paths, or bundle IDs alone. Bind per-operation/resource authority to that identity on sockets/pipes/XPC/Binder/D-Bus/native messaging/shared memory/loopback.
- Review final merged manifests, exported activity/service/receiver/provider aliases, intent filters, signature permissions/path grants, entitlements, signing, installer ACLs, and native-messaging registration. Source declarations may be overridden during packaging.
- Protect socket/pipe/shared-memory creation permissions and lifecycle; prevent stale/inherited handles, world-writable paths, reused request IDs, or restart state from crossing peers. Authenticate before cancellation/reply handling.
- Privileged sudo/polkit/UAC/XPC helpers validate operations and normalized destinations themselves. Install/update/repair authorization must bind immutable bytes; prevent lower-trust manifests/scripts/workdirs/symlinks from changing after approval. Use descriptor-relative race-safe file operations and verify final ownership.
- Scope keychain/keystore/local-token access, backups/logs/clipboard/notification previews to intended app/profile/user. Apply account switch/logout/device restore cleanup to databases, webviews, widgets, notifications, background jobs, and cached biometric approval.
- Bind biometric/user-presence/notification/widget/shortcut/deferred confirmations to displayed action, final resource, account, expiry, and relevant foreground state. A prior prompt is not blanket authority.
- Validate using dummy profiles in isolated local/emulator fixtures. Unknown OS versions, device policy, package signing/manifest merges, entitlements, or ACLs are validation gaps; do not interact with real users' apps or secrets.

## Native memory, FFI, binary, JIT, kernel

Prefer memory-safe APIs/languages where practical. For each parser/FFI boundary track accepted representation/length, checked representation, allocation, owner, consumer, thread, and teardown; re-derive the worst accepted case across every caller.

- Check both source and destination capacity before read/write, accounting for prefix/alignment/padding/terminator and short inputs. Use checked arithmetic for addition/subtraction/multiplication, negative-to-unsigned conversion, narrowing, sentinel values, indexing, and allocation. Keep bytes/elements/code-units/pages/pointer-depth consistent.
- Initialize all observable bytes, padding, structs, and vector outputs before comparing/hashing/serializing/returning them. Do not expose uninitialized capacity as length.
- Preserve ownership/lifetimes across callbacks/timers/queues/iterators/views/realloc and all error/cancel/close paths. Drain observers before free/unload; prevent use-after-free, double free, stale aliases, invalid downcasts, tag/union/vtable/handle confusion.
- Use correct atomic refcounts, locking, and ownership transfer; prevent check/use races, unsafe lazy initialization, signal-handler interactions, and teardown races. Avoid inconsistent lock ordering or locks across callbacks/blocking I/O. Test schedules deterministically; hypothetical races are not proof.
- Verify both sides of FFI: pointer-length units, allocation/free/pinning/aliasing/null/zero-length/callback retention, layout/alignment/packing/endian/integer width/enum/calling convention across architectures/build flags. Convert exceptions/panics safely at ABI boundaries; enforce thread affinity and teardown ordering.
- Load libraries/plugins/helpers only from intended ownership/trusted search roots; avoid bare-name/workdir/environment fallbacks in privileged contexts. Bind verified file identity to the actual mapped image, including replacement races, slices, and embedded resources.
- Validate binary section/relocation/symbol/bytecode/debug offsets/counts/overlap and representation before use. Compare interpreter/validator/optimizer/JIT behavior for type/bounds/side-effect/lifetime agreement. Unload/reset must drain threads/callbacks/live code pointers and views, including failed-load cleanup.
- Kernel/driver/user-copy interfaces must validate size/direction/access and resource authority. Copy mutable user input once or revalidate the later copy; check dispatch indices, compat paths, object retain/release, observers, and final interface ownership/reachability.
- Use small boundary fixtures, existing fuzz corpora, sanitizers, debugger fault classification, and deterministic race harnesses only under the adversarial-execution sandbox. Note architecture/ABI/build/allocator conditions and instrumentation gaps (assembly, JIT, custom allocators, foreign libraries).
- State the observed effect precisely: invalid read/write, stale alias, wrong object, uninitialized disclosure, unauthorized image load, deadlock, or termination. A panic/crash is not proof of memory corruption, code execution, or shared-service impact. Stop at the minimum invariant failure; do not develop post-corruption techniques.

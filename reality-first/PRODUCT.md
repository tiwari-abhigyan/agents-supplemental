# Product and client quality

- Tie implementation to a concrete user outcome and acceptance criteria; verify behavior beyond the ideal demo.
- Cover loading, empty, invalid-input, error, permission-denied, slow, offline, retry, and cancellation states where relevant. Avoid duplicate submissions and misleading success messages.
- Preserve API/client contracts and supported browser/device/version behavior. Check stale tabs, account switching, cached state, and interrupted flows when they affect correctness.
- Use semantic accessible controls, keyboard navigation, visible focus, labels, readable contrast, and understandable errors. Do not rely solely on color or hover.
- Keep server authority independent of client UI. Do not expose sensitive data in client bundles, analytics, screenshots, or notifications; apply security guidance for trust-sensitive flows.
- Verify with the tools available: tests, local render/browser checks, or source inspection. Do not claim visual, accessibility, or device testing that did not occur.
- Document material product tradeoffs and missing acceptance facts; do not silently invent requirements or broaden the feature.

**Done:** requested behavior works across relevant states; compatibility and verification limitations are explicit.

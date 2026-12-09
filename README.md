# Agents Supplemental

**Small, task-selected guides for more grounded and security-aware coding agents.**

Built for context-limited, on-premises models handling confidential product work. Also usable with other coding agents that can read Markdown instructions. Start with a short core skill, then load only the guides relevant to the next action.

No runtime dependency for reading the skills; the optional goal-tracking CLI uses the Python 3.9+ standard library. No hosted service, telemetry, or automatic network calls. These are instructions—not an enforcement engine or a guarantee of model accuracy.

## Task-selected skills

| Skill | Purpose | Load when |
|---|---|---|
| [reality-first](reality-first/SKILL.md) | Verify facts before acting; diagnose failures; make small changes; protect data; preserve concise state | Planning, coding, testing, deployment, operations, and handoff |
| [secure-engineering](secure-engineering/SKILL.md) | Apply security invariants throughout the product lifecycle | Designing or changing trust-sensitive code, data, clients, infrastructure, or operations |

**Reality-first** covers planning, verification, code changes, confidentiality, data/migrations, operations, product/client quality, and continuity. Most topic guides are approximately 130–350 words.

**Goal-tracking** is a self-contained optional tracker, not a skill-only guide: all its instructions, scripts, database selection, and SQLite data live in `goal-tracking/` (Python 3.9+ standard library, offline). See [goal-tracking/README.md](goal-tracking/README.md).

**Secure-engineering** covers web/auth/browser, cloud/CI/releases, data/messaging/availability, AI/MCP, native/mobile/IPC, and memory safety. Its [coverage map](secure-engineering/COVERAGE.md) explains the adaptation from Cloudflare's audit material.

## Install into a product

Obtain a local copy of this repository using your approved process. From its root, replace `/path/to/product` below with the intended project:

```sh
mkdir -p /path/to/product/.agents/skills
cp -R reality-first secure-engineering /path/to/product/.agents/skills/
cp -R goal-tracking /path/to/product/goal-tracking   # optional; copy the whole folder, not its private DB/pointer
```

If those destination folders already exist, review and merge changes rather than overwriting local customizations. Copy each **whole directory**, including licenses and supporting guides. You may install either skill alone; remove the unused skill's instruction from the template. For goal tracking, add the one routing line from `goal-tracking/README.md` to the product's `AGENTS.md`; its database, pointer, and backups must not be committed.

Merge [examples/AGENTS.md](examples/AGENTS.md) into your product's root `AGENTS.md`. **Do not replace existing project instructions.** The root [AGENTS.md](AGENTS.md) in this repository is for contributors, not installation.

Agent support and discovery paths vary. For an agent using another instructions file or skill location, adapt the paths accordingly. Explicit instructions are recommended; do not depend on automatic skill activation.

## Usage

```text
Use reality-first to diagnose this failing build. Verify the installed versions.
Use both skills to implement account linking with relevant negative tests.
Review this migration and rollback plan; do not execute it.
Resume from the tracker's where and brief output; recheck evidence before relying on completion.
```

Load only the relevant guides, reuse them within the current context, and reload after context reset or changes. Keep persistent state short; do not copy all guidance into every prompt.

### Outbound approval is mandatory

Before browsing/searching, downloads, remote tools/models, API calls, uploads, or automatic telemetry, the agent must obtain explicit user approval for:

**purpose · destinations · data sent · bounded task/session scope and cost**

Public documentation is included. General internet permission is not scoped approval. Reapproval is required if the bounds change. Without approval, work offline or report the blocked check. Approval never permits confidential disclosure by implication.

This is a behavioral rule. Enforce it with network isolation/allowlists, tool permissions, secret isolation, approval gates, and protected-branch CI/review where consequences matter. A model can ignore or misunderstand instructions.

## What this is not

- Not a full audit, penetration-test harness, compliance certification, or production authorization.
- Not a replacement for tests, human review, sandboxing, or operational controls.
- Not a measured claim that a particular model becomes accurate or safe. Validate behavior with your own tasks and models.

## Repository layout

```text
reality-first/        Core process skill + eight topic guides
goal-tracking/       Optional self-contained SQLite tracker (scripts, docs, DB selection)
secure-engineering/  Core security skill + lifecycle/domain guides
examples/AGENTS.md   Consumer instruction template
scripts/validate.py  Dependency-free, offline structure checks
CONTRIBUTING.md      Contribution and review expectations
SECURITY.md          Safe reporting guidance
NOTICE               Attribution and license boundaries
```

## Validate locally

Python 3.9+ is needed for repository validation and the optional tracker:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s goal-tracking -p 'test_*.py'
```

The check validates local Markdown file links, skill metadata/routing, fences, and required packaging files. It does not contact the internet, verify external URLs, scan for all secrets, evaluate model compliance, or certify security. See [CONTRIBUTING.md](CONTRIBUTING.md) for review scenarios.

## License and attribution

- Original repository material and `reality-first`: **Apache-2.0**, see [LICENSE](LICENSE) and [reality-first/LICENSE](reality-first/LICENSE).
- `secure-engineering`: **MIT**, see [secure-engineering/LICENSE](secure-engineering/LICENSE). Adapted from [Cloudflare's security-audit-skill](https://github.com/cloudflare/security-audit-skill); upstream copyright and license are retained.

See [NOTICE](NOTICE) for scope and modification details. This project is not affiliated with or endorsed by Cloudflare.

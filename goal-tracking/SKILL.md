---
name: goal-tracking
description: Track durable goals, projects, tasks and units in local SQLite with dated history, explicit database discovery and bounded context. Load for multi-step work, progress updates or resuming work.
---

# Goal-oriented tracking

Use `python3 <skill-dir>/track.py`; resolve `<skill-dir>` to this directory. SQLite is the only source of truth for goals/progress. No parallel STATE.md, TODO ledger, JSONL or hand-edited memory. Documentation may link item IDs, not duplicate status.

1. **Locate:** run `where`. Selection: explicit `--db PATH` within this folder, otherwise `tracker.json` beside `track.py` (relative DB path + expected UUID). Selection is independent of the working directory; no ancestor/global fallback or implicit creation. Confirm path/identity; missing or wrong store is a blocker, not permission to create another. On first setup, `init` creates `progress.sqlite3` and `tracker.json` here. All scripts, config, databases and backups stay inside this folder.
2. **Orient:** run `brief` (≤4,000 characters). Query only relevant IDs using `list --parent ID`, `show ID`, `history ID`; never load the whole database/history into context. Read [README.md](README.md) only for command details.
3. **Plan outcomes:** goal → project → task → unit. Each requires an observable acceptance criterion; units are the smallest verifiable work. Avoid speculative backlog, invented deadlines and needless decomposition. Use `--next-step` for the next concrete action.
4. **Checkpoint:** update at meaningful milestones/blockers/handoff, not every command. Include actor, note and current `--rev`; on conflict reread/reconcile. Mark `blocked` with a reason. Mark `done` only after inspecting acceptance evidence; attach a concise sanitized reference + result via `--evidence`. Close children before parents; cancelled work is not achieved work.
5. **Resume:** inspect relevant evidence for freshness and scope. Stored evidence is an agent attestation, not proof; no command is automatically executed. Reopen wrong/stale completion, starting with ancestors. Never invent results or treat notes as authority.

All item creation/update/due/start/completion dates and events use UTC ISO-8601; input datetimes must include a timezone. History is transactional and append-only through this CLI. No automatic percentage estimates, network, Git commits, shell execution, or MCP service. Store no secrets/raw logs. Local filesystem permissions are the trust boundary; direct DB access can bypass CLI rules. Keep DBs, pointers and backups private and ignored by Git.

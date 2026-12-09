# Reality-first: compact product-work discipline

For context-limited, confidential local models. One core loop plus eight action-selected guides; no external service, runtime, subagent, or reporting dependency. This supplements security skills rather than replacing them.

## Install

From this repository, replace `/path/to/product` with the intended project:

```sh
mkdir -p /path/to/product/.agents/skills
cp -R reality-first /path/to/product/.agents/skills/
```

Merge [AGENTS.snippet.md](AGENTS.snippet.md) into the product's **root `AGENTS.md`**. Do not overwrite existing instructions. If the agent uses another instruction filename or skill directory, adjust the entry and paths. No instruction has been added to a product automatically.

## Context budget

- Load `SKILL.md` once per context, plus only guides matching the next action.
- Most guides are roughly 130–350 words. Do not preload the whole directory or this installation README during tasks.
- Keep persistent state around 300 words using `CONTINUITY.md`; no command transcripts or duplicate checklists.
- Use an existing state convention where available. Do not put the entire skill into `STATE.md`.

Example routing: UI fix → CHANGE + PRODUCT + VERIFY; cloud rollout → OPERATE + VERIFY + CONFIDENTIALITY; migration → DATA + CHANGE + VERIFY (OPERATE when deploying). Load CONTINUITY for resume/handoff and other guides only when needed.

## Enforcement limits

`AGENTS.md` is a required instruction for agents that honor it, not a technical guarantee. Enforce high-consequence rules outside the model: deny unauthorized egress, restrict credentials/tools, require approval for shared/destructive operations, and protect branches with required tests/review. Avoid relying on the model to police its own permissions.

The loop addresses guessing, undiagnosed failures, unsafe stage chaining, stale assumptions, version gaps, happy-path-only checks, and lost state through general rules rather than incident-specific prompts.

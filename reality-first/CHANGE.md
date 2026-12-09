# Safe implementation

- Inspect working-tree changes, affected code, callers, tests, and dependency/runtime versions. Preserve others' work; do not reset or overwrite unrelated files.
- Make the smallest coherent diff. Follow project conventions; avoid opportunistic rewrites, speculative abstractions, and new dependencies without need.
- Verify actual library APIs and supported syntax. Check plugins, generated bindings, build prerequisites, and lockfiles before changing versions/configuration.
- Preserve public contracts, authorization, validation, error semantics, and compatibility across alternate callers and rollout versions. Apply existing security guidance when boundaries change.
- Reproduce a bug narrowly where safe; add a regression check. For new behavior, test acceptance criteria and relevant negative paths.
- Inspect scripts/hooks before execution. Review dependency changes and their execution/network effects; installation is not an automatic remedy for an unknown command.
- Review the final diff for accidental files, secrets, stale comments, generated changes, and weakened checks. Run appropriate tests/lint/types/build; state anything unavailable.

**Done:** focused diff, contract preserved or explicitly changed, observed verification, and no concealed test failures.

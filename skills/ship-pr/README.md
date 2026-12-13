# ship-pr

Takes the current work from a dirty tree to a pushed, self-reviewed pull request in one command.

## When it runs

Only when you type `/ship-pr`. The agent never starts it on its own, because it commits and pushes: its description says so, and it sets `disable-model-invocation: true` for agents that support that field.

## Requirements

- A git repo with an `origin` remote.
- The forge's CLI, logged in. Usually that's [`gh`](https://cli.github.com) (`gh auth login`).

## What it does

1. **Preflight:** checks the branch and remote, and creates a feature branch if you're on the default one. It leaves out anything that looks like a secret (`.env*`, `credentials*`, `*.local.json`, keys) and tells you what it skipped.
2. **Verify:** runs the repo's documented check from `AGENTS.md` / `CLAUDE.md`, or the project's own lint, typecheck and tests. It fixes failures until they pass.
3. **Commit:** makes logical commits with plain-language conventional-commit titles.
4. **Push:** `git push -u origin <branch>`.
5. **Pull request:** opens one with `gh pr create` if the branch has none, using the repo's PR template or PR skill when there is one.
6. **Self-review:** reads the full `gh pr diff`, fixes real bugs and missed surfaces, and pushes the fixes. It skips style nitpicks.
7. **CI and review comments:** fixes real check failures and valid comments, and replies to the comments it dismisses with a one-line reason.

It finishes with the PR URL, the commits it pushed, the check status, and anything left for you.

## Guardrails

- Never merges. Merging is left to you.
- No force-push, no rebase, no amending pushed history, unless you ask for it.
- No AI attribution in commits or PR bodies: no `Co-Authored-By` trailers and no "Generated with" lines.
- If CI is still running, it reports the state and stops instead of polling. Run `/ship-pr` again to pick up where it left off.

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.

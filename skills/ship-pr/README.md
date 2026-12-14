# ship-pr

Takes the current work from a dirty tree to a pushed, self-reviewed pull request in one command.

## When it runs

Only when you type `/ship-pr`. The agent never starts it on its own, because it commits and pushes: its description says so, and it sets `disable-model-invocation: true` for agents that support that field.

## Requirements

- The sibling [unslop-code](../unslop-code) skill for code changes. The repo installer links both skills.
- A git repo with an `origin` remote.
- The forge's CLI, logged in. Usually that's [`gh`](https://cli.github.com) (`gh auth login`).

## What it does

1. **Preflight:** checks the branch and remote, and creates a feature branch if you're on the default one. It leaves out anything that looks like a secret (`.env*`, `credentials*`, `*.local.json`, keys) and tells you what it skipped.
2. **Clean up code.** Runs `unslop-code` on the selected code changes before verification. Skips this step for documentation-only changes.
3. **Verify:** runs the repo's documented check from `AGENTS.md` / `CLAUDE.md`, or the project's own lint, typecheck and tests. It fixes failures until they pass.
4. **Commit:** makes logical commits with plain-language conventional-commit titles.
5. **Push:** `git push -u origin <branch>`.
6. **Pull request:** opens one with `gh pr create` if the branch has none, using the repo's PR template or PR skill when there is one.
7. **Self-review:** reads the full `gh pr diff`, fixes real bugs and missed surfaces, and pushes the fixes. It skips style nitpicks.
8. **CI and review comments:** fixes real check failures and valid comments, and replies to the comments it dismisses with a one-line reason.

It finishes with the PR URL, the commits it pushed, the check status, and anything left for you.

## Guardrails

- Never merges. Merging is left to you.
- No force-push, no rebase, no amending pushed history, unless you ask for it.
- No AI attribution in commits or PR bodies: no `Co-Authored-By` trailers and no "Generated with" lines.
- If CI is still running, it reports the state and stops instead of polling. Run `/ship-pr` again to pick up where it left off.

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.

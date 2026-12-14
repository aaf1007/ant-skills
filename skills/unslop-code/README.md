# unslop-code

Cleans up a code change using the surrounding code and tests as a guide. For example, it can replace a new helper with an existing one after checking that both handle missing values the same way.

## When it runs

The agent can select it after implementation or when you ask to simplify a diff. Run it directly with `/unslop-code` in Claude Code or `$unslop-code` in Codex. [ship-pr](../ship-pr) calls it before verification.

## Requirements

Cleanup uses `~/.agents/taste.md` when present. Otherwise it uses the [maintainer's defaults](../taste/references/default.md) if installed. Run [init-taste](../init-taste) to build your own profile.

The agent needs the diff or selected code. Repository instructions and automated checks are optional. [SKILL.md](SKILL.md) defines how to judge complexity and verify edits when starting from scratch.

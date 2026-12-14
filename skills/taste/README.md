# taste

Teach your agent how you choose between valid designs. Run `/taste` in Claude Code or `$taste` in Codex to compare two small code examples and discuss the tradeoff.

| Request | Result |
|---|---|
| `/taste learn from this diff` | Checks whether a design choice reflects your preferences before saving it. |
| `/taste remember that I prefer early returns in validation code` | Saves a preference scoped to validation. |
| `/taste review my preferences` | Summarizes your profile and highlights conflicts. |
| `/taste challenge my preference for early returns` | Shows where that choice can make code harder to follow. |
| `/taste forget my preference for early returns` | Removes that preference. |

## Storage and use

The [maintainer's profile](references/default.md) is the default. Run [init-taste](../init-taste) to build your own through an interview. Editing a single default with `taste` instead creates a personal copy with your change.

Your local `~/.agents/taste.md` replaces the entire default profile. An empty file opts out of all defaults. Move the file aside to follow the repo's defaults again.

[unslop-code](../unslop-code) reads the profile during cleanup, including when [ship-pr](../ship-pr) invokes it. You can also ask the agent to apply your taste while implementing or reviewing a change. Project requirements take priority.

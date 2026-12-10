# ant-skills

My [Claude Code skills](https://code.claude.com/docs/en/skills), grouped by what they're for. Each skill has its own README with details.

## Skills

| skill | what it does | how it starts |
|---|---|---|
| **development** | | |
| [`component-scout`](development/component-scout) | searches my bookmarked UI component libraries (shadcnblocks, Aceternity, 21st.dev, prompt-kit and 9 more) for ready-made components before building UI by hand | on its own when Claude builds UI, or `/component-scout` |
| [`ship-pr`](development/ship-pr) | commits, pushes, opens or updates the PR, self-reviews the diff, then checks CI and review comments | `/ship-pr` only |
| **content-creation** | _(none yet)_ | |

## Install

```bash
git clone https://github.com/aaf1007/ant-skills.git ~/ant-skills
~/ant-skills/install.sh
```

`install.sh` symlinks each skill into `~/.claude/skills/<name>`. Claude Code only finds skills one folder deep, so the category folders exist only in this repo. Because they're symlinks, edits here take effect right away.

To link somewhere else, set `CLAUDE_SKILLS_DIR`:

```bash
CLAUDE_SKILLS_DIR=/path/to/project/.claude/skills ~/ant-skills/install.sh
```

If `~/.claude/skills/<name>` is already a real folder rather than a symlink, the script skips that skill and says so. Move the folder aside and run it again.

**Update:** `git pull`. The links point into the repo, so there's nothing to reinstall. Run `./install.sh` again only if new skills arrived.

**Uninstall a skill:** `rm ~/.claude/skills/<name>`. This removes only the link; the repo copy stays.

## Layout

```text
<category>/
  <skill-name>/
    SKILL.md     # what Claude reads: frontmatter (name, description) + instructions
    README.md    # what people read on GitHub
    ...          # any scripts the skill runs (e.g. scout.py)
```

## Adding a skill

1. Create `<category>/<skill-name>/SKILL.md`. Make a new category folder if none fits.
2. Add a `README.md` next to it saying what the skill does, how it starts, and what it needs. Put instructions for Claude in `SKILL.md` only; Claude Code doesn't load the README.
3. Run `./install.sh`.
4. Add a row to the table above, then commit and push.

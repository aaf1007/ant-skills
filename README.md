# ant-skills

My [agent skills](https://agentskills.io): plain `SKILL.md` folders that work with any agent that supports the format, such as Claude Code, Codex or Cursor. Each skill has its own README with details.

## Skills

Every skill lives in [`skills/`](skills). The sections below only group them by what they're for.

### Development

| skill | what it does | how it starts |
|---|---|---|
| [`catch-up`](skills/catch-up) | summarizes what changed, which decisions are settled and what still needs you. Read-only by default, with options to dig deeper, hand off, resume or clean up | say "catch me up", use `/catch-up` in Claude Code or `$catch-up` in Codex |
| [`persist`](skills/persist) | works through setbacks, saves checkpoints, commits verified changes separately and checks PR size. Runs [break-feature](skills/break-feature) in parallel when allowed | ask for persistent mode, use `/persist` in Claude Code or `$persist` in Codex |
| [`design-with-me`](skills/design-with-me) | helps you plan a project one engineering decision at a time, challenges assumptions and records tradeoffs and acceptance tests | ask for architecture coaching, use `/design-with-me` in Claude Code or `$design-with-me` in Codex |
| [`component-scout`](skills/component-scout) | searches my bookmarked UI component libraries (shadcnblocks, Aceternity, 21st.dev, prompt-kit and 9 more) for ready-made components before building UI by hand | on its own when the agent builds UI, or `/component-scout` |
| [`taste`](skills/taste) | applies [my engineering preferences](skills/taste/references/default.md) or your own local profile | during design and review, or `/taste` to refine a preference |
| [`init-taste`](skills/init-taste) | interviews you about coding tradeoffs and saves your own profile in `~/.agents/taste.md` | `/init-taste` in Claude Code or `$init-taste` in Codex |
| [`unslop-code`](skills/unslop-code) | simplifies code changes using project conventions and optional personal preferences | after implementation, during `/ship-pr`, or on demand with `/unslop-code` |
| [`break-feature`](skills/break-feature) | tries to break a feature, diff or PR with adversarial tests, then reports the shortest reproducible failures | on its own when you say "try to break this", or `/break-feature` |
| [`ship-pr`](skills/ship-pr) | cleans up code, verifies, commits, pushes, opens or updates the PR, self-reviews the diff, then checks CI and review comments | `/ship-pr` only |
| [`ownership`](skills/ownership) | walks you through a code change, or quizzes you on it until you can explain what it does, why, and what could break; depth scales with the size and risk of the change, and blind spots come back for a re-quiz days later | on its own when you ask how a change works ("explain how this works") or to be quizzed on it, or `/ownership` |

### Learning

| skill | what it does | how it starts |
|---|---|---|
| [`tutor`](skills/tutor) | teaches a topic to mastery by asking questions: diagnostic, a 0–5 skill map, strict grading, surprise reviews and a final test | on its own when you say "teach me", "quiz me" and similar, or `/tutor` |

### Content creation

_None yet._

## Install

**Any agent**, with the [`skills`](https://github.com/vercel-labs/skills) CLI. It asks which skills and which agents:

```bash
npx skills add aaf1007/ant-skills
```

**Linked to this repo**, for editing the skills:

```bash
git clone https://github.com/aaf1007/ant-skills.git ~/ant-skills
~/ant-skills/install.sh                                # links into ~/.claude/skills
~/ant-skills/install.sh ~/.agents/skills ./.claude/skills   # or into any skills folders you name
```

`install.sh` symlinks each skill into every folder you pass. Because they're symlinks, edits here take effect right away. If a skill's name is already taken by a real folder rather than a link, the script skips it and says so. Move the folder aside and run it again.

**Update:** `git pull`. The links point into the repo, so there's nothing to reinstall. Run `./install.sh` again only if new skills arrived.

**Uninstall a skill:** delete its link, e.g. `rm ~/.claude/skills/<name>`. The repo copy stays.

## Layout

```text
skills/
  <skill-name>/
    SKILL.md     # what the agent reads: frontmatter (name, description) + instructions
    README.md    # what people read on GitHub
    ...          # any scripts the skill runs (e.g. scout.py)
```

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md`.
2. Add a `README.md` next to it saying what the skill does, how it starts, and what it needs. Put instructions for the agent in `SKILL.md` only; agents don't load the README.
3. Run `./install.sh`.
4. Add a row to the right section above (or start a new section), then commit and push.

# component-scout

Searches my bookmarked UI component libraries for ready-made components before your agent builds UI by hand.

One query hits 13 libraries at once (Aceternity, shadcnblocks, 21st.dev, Space UI, Planes, Skecher, Componentry, BoardUI, Neobrutalism, prompt-kit, HeroUI, Mantine UI, Lucide) and returns a preview link and an install command for each match.

## When it runs

- **On its own:** the agent loads it when it's about to design or build front-end UI, such as a page, section, dashboard, form, chat interface, animation or icon.
- **By hand:** type `/component-scout`, or ask your agent to use the component-scout skill.

When it runs, the agent breaks the design into pieces, checks your stack in `package.json` and `components.json`, and searches for each piece. It then reads the best candidates' source, reports one pick per piece, and installs the free ones. It asks before installing anything Pro or anything that pulls in a heavy dependency. The full procedure is in [`SKILL.md`](SKILL.md).

## Requirements

`python3` and nothing else: the searcher uses only the standard library, so there's no `pip install`. Each library's index is downloaded once and cached for 7 days in `~/.cache/component-scout`. 21st.dev isn't cached; it's searched live on every query.

## Running the searcher yourself

```bash
python3 -I skills/component-scout/scout.py "pricing" "date picker" "chat input"
```

| flag | does |
|---|---|
| `--per-source N` | max hits per library (default 4) |
| `--only a,b` | search only these sources, e.g. `--only prompt-kit,boardui` |
| `--refresh` | ignore the 7-day cache and re-download indexes |
| `--list` | show every source, how many items it indexed, and its stack |

Example, trimmed:

```text
$ python3 -I scout.py "chat input" --per-source 2 --only prompt-kit

# chat input

## prompt-kit  [shadcn+tailwind, AI chat UI]
- prompt-input — An input field designed for chat interfaces, allowing users to enter and submit text prompts to an AI model
  preview: https://www.prompt-kit.com/docs/prompt-input
  install: npx shadcn@latest add "https://www.prompt-kit.com/c/prompt-input.json"
- chat-container — A component for creating chat interfaces with intelligent auto-scrolling behavior, ...
  preview: https://www.prompt-kit.com/docs/chat-container
  install: npx shadcn@latest add "https://www.prompt-kit.com/c/chat-container.json"
```

A `(pro)` after a title means the component needs a paid license.

## Sources

| source | stack | best for |
|---|---|---|
| [aceternity](https://ui.aceternity.com) | shadcn + Tailwind + motion | animated effects, hero and landing sections (`/blocks/` are Pro) |
| [shadcnblocks](https://www.shadcnblocks.com) | shadcn + Tailwind | ~7,000 marketing and app blocks; many are Pro |
| [21st](https://21st.dev) | shadcn + Tailwind | huge community catalog, searched live by tag |
| [spaceui](https://www.spaceui.one) | shadcn + Tailwind v4 | primitives with many variants, interactions, hooks |
| [planes](https://useplanes.com) | shadcn + Tailwind, WebGL | polished WebGL and motion sections; mostly Pro |
| [skecher](https://skecher-ui.com), [componentry](https://componentry.dev) | shadcn + Tailwind + motion | small sets of distinctive motion components |
| [boardui](https://www.boardui.com) | shadcn-style registry | dashboards, charts, AI-agent UI |
| [prompt-kit](https://www.prompt-kit.com) | shadcn + Tailwind | AI chat UI: prompt input, messages, markdown, code blocks |
| [neobrutalism](https://www.neobrutalism.dev) | shadcn + Tailwind | the neobrutalist look |
| [heroui](https://heroui.com), [mantine-ui](https://ui.mantine.dev) | HeroUI / Mantine | only projects already on those frameworks |
| [lucide](https://lucide.dev) | `lucide-react` | icons |

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.
- [`scout.py`](scout.py): the searcher.

## Adding a source

Add an entry to `SOURCES` in `scout.py`. Most component sites publish a `/r/registry.json` (shadcn registry) or an `/llms.txt`; look for those first. A source can also be indexed from a sitemap, an HTML page or a tags file; the existing entries show each kind. Then run `--list` to check it indexed.

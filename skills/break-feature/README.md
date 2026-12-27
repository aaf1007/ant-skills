# break-feature

Tries to break a feature, diff or PR before you ship it. It runs the normal path once, picks the most costly failure a user could see, then looks for the shortest sequence that causes it: odd inputs, cancels and retries, or switching away with work in flight.

## When it runs

The agent can select it when you say "try to break this" or ask to stress-test a change. Run it directly with `/break-feature` in Claude Code or `$break-feature` in Codex.

You get confirmed failures first, with steps and evidence, then what held up and what couldn't be tested. It leaves production code unchanged unless you ask for a fix.

## Requirements

The agent needs a checkout it can run. When it can delegate, it gives the testing to one cheap model such as Haiku; otherwise it tests by itself.

Desktop checks for Electron apps use Playwright and a graphical session. See the [Electron guide](references/electron.md).

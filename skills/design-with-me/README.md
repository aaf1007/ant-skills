# design-with-me

Plan a feature one engineering decision at a time. You take the first shot at a solution. The agent tests it with a concrete failure case, helps you compare tradeoffs and records what you chose.

## Try it

```text
/design-with-me I want to share memory between coding agents. Help me decide how updates should work.
```

In Codex, use `$design-with-me`. You can also ask the agent to coach you through an architecture decision.

If you suggest that the newest message always wins, the agent might ask “Yesterday you chose PostgreSQL. Today you asked whether SQLite would be faster. Which database should the next agent use?”

## Steer the conversation

| Say | What happens |
| --- | --- |
| Quick pass | Cover one to three important choices |
| Just tell me | Get a recommendation and the tradeoffs |
| Recap | Review decisions and the next open question |
| Save state | Get a summary to resume in another session |
| Wrap up | Turn the discussion into a plan with rationale, risks and acceptance tests |

## Requirements

An agent that supports skills. No API keys, extra tools or existing codebase required. See the [installation instructions](../../README.md#install).

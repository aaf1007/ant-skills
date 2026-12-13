# tutor

Turns your agent into a personal tutor that takes you from your current level to real mastery of a topic. It teaches mostly by asking questions (the Socratic method), so you reason your way to the answer instead of reading a lecture.

## When it runs

- **On its own:** when you clearly ask to be taught, for example "teach me", "tutor me", "quiz me", "drill me" or "help me master".
- **By hand:** type `/tutor`, or ask your agent to use the tutor skill.

It stays out of one-off questions like "explain X" or "what is X": those get a normal answer. If it can't tell which you want, it asks once: "Want a quick answer, or should I actually teach you this properly?"

## How a session goes

1. **Split the topic.** The agent breaks it into 4–10 subskills. A broad topic gets a two-level tree, and you start on one branch.
2. **Diagnostic.** It asks 3–5 questions, one at a time and from easy to hard, to find your starting level. It teaches nothing during this step.
3. **Skill map.** It shows where you stand on each subskill and suggests where to start. You can pick somewhere else.
4. **Teaching loop.** For each subskill, it asks one question and waits. It asks you to predict, explain why, spot the flaw in a wrong claim, or apply an idea to a new case.
   - **When you're wrong,** it doesn't give the answer. It asks a narrower question that exposes the contradiction. It only explains after 2–3 failed tries, and then tests the same idea again from another angle.
   - **When you're right,** it sometimes pushes back ("are you sure? what about X?") to check you can defend the answer.
   - **When tools are available,** it sets hands-on exercises, such as writing a query or predicting what code prints, and checks your actual output.
5. **Final assessment.** Once every subskill reaches the target level, you get a mixed test: at least one question per subskill plus one problem that combines them. Pass, and you get the final map and a list of your weakest areas. Fail, and you go back to the loop.

## The skill map

Each subskill has a level from 0 to 5:

| level | means |
|---|---|
| 0 | unaware |
| 1 | heard of it |
| 2 | can follow along |
| 3 | can do it with help |
| 4 | can do it independently (the default target) |
| 5 | can teach it and handle edge cases (the target if you ask for full mastery) |

The map is shown again every time a level changes:

```text
Topic: SQL joins                         overall: ██████░░░░ 58%
-----------------------------------------------------------------
inner joins           [████████░░]  4/5  * independent
outer joins           [██████░░░░]  3/5  <- current focus
self joins            [██░░░░░░░░]  1/5
-----------------------------------------------------------------
```

## How strictly it grades

- **Two separate checks before a level goes up.** At least one of them has to be recall, not right after you were told the answer.
- **Half-right counts as wrong.** It keeps probing until it knows whether you actually understand.
- **Surprise reviews.** It re-tests earlier subskills without warning, and lowers the level if you miss.
- **Level 5 is earned twice over.** You have to handle an edge case and explain the idea well enough to teach it.
- **No flattery.** "Not quite: why would X happen if Y were true?" instead of "Great try!"

## Commands you can use anytime

| say | does |
|---|---|
| `show progress` | shows the skill map |
| `harder` / `easier` | changes the difficulty |
| `just tell me` | gives the answer to the current question, then goes back to asking |
| `save state` | prints a compact block (topic, levels, misconceptions, what's been covered) to paste into a new session |
| `resume from:` + the block | picks up where the saved session left off |

## Limits

- **Progress lives in the conversation.** Nothing is written to disk. To continue in a new session, use `save state` and paste the block back with `resume from:`.
- **Reviews only happen within one session.** It doesn't schedule reviews across days.
- **It teaches from what the model knows.** It doesn't read course notes, docs or a codebase unless you point it at them.

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.
- [`LICENSE.md`](LICENSE.md): Jane Street's MIT license for the original skill.

## Credits

Based on [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) by Jane Street, MIT License, Copyright (c) 2026 Jane Street Group, LLC.

# ownership

Quizzes you on your own code change until you actually own it: what it does, why it's built that way, and what could break. It's for the moment before you open a PR or ship, especially when an agent wrote most of the code and it went over your head.

It teaches by asking, the same way [`tutor`](../tutor) does, but the material is your diff instead of a topic, and a session takes minutes instead of a whole course.

## When it runs

- **On its own:** when you ask to own, check your understanding of, or be quizzed on a diff, branch, commit or PR.
- **By hand:** type `/ownership`, or ask your agent to use the ownership skill.

A plain "what does this function do?" gets a normal answer. If it's unclear which you want, the agent asks once.

## How a session goes

1. **Reads the change.** By default it covers your branch against its base branch, plus uncommitted work. Name a PR, commit range or files to cover those instead. It also reads the surrounding callers and tests.
2. **Sizes it up.** It picks the depth from the size of the change and how risky it is, tells you the plan in one line, and lets you change it.

   | change | ownership points | questions, roughly |
   |---|---|---|
   | small and low-risk (about 50 lines or fewer, 1–2 files) | 1–2 | 3 |
   | medium | 3–5 | 8–12 |
   | large, or anything risky | 5–7 | 15 or more |

   **Counts as risky:** data writes, migrations or deletes; auth, permissions or secrets; money; concurrency; a public API other code depends on; infra, config or deploy; anything hard to undo.
3. **Splits it into ownership points.** One idea per point, not one file per point. For example: "how the picker gets effort levels", "the cache fallback", "why the retry is capped". It always includes the change's purpose and how it's tested.
4. **You explain first.** "In your own words: what does this change do, and why was it needed?" Nothing is explained to you before you answer.
5. **Questions about the real code.** Each one quotes actual lines and asks you to predict, explain why, say what breaks if a line goes, trace where a value comes from, handle an edge case, or name the test that would catch a regression.
   - **When you're wrong,** you don't get the answer. You get a narrower question until you find it yourself, or an explanation after 2–3 misses.
   - **When you're right,** it sometimes pushes back to check you can defend it.
6. **Final teach-back and verdict.** You explain the whole change in 3–5 sentences. Then you get either **"You own this"** or **"Not yet"**, with the blind spots listed.

## The ownership map

Each point has a level from 0 to 4:

| level | means |
|---|---|
| 0 | didn't know it was there |
| 1 | know what it does |
| 2 | can explain why |
| 3 | can predict its behaviour and edge cases (the target) |
| 4 | could debug or change it alone (the target for risky points) |

```text
Change: feat/effort-levels                 owned: ██████░░░░ 3/5 points
------------------------------------------------------------------
effort-level lookup     [████████░░]  4/4  * owned
cache fallback  (risk)  [██████░░░░]  3/4  <- current
model list cap          [███░░░░░░░]  1/3
------------------------------------------------------------------
```

A level only goes up after two correct answers to separate questions, at least one of them asked cold. Half-right counts as not yet.

## What you get at the end

- **The verdict:** "You own this", or "Not yet" with each blind spot and its level.
- **Findings:** bugs the questions uncovered, plus **simplify candidates**, meaning code that was hard to explain because it's convoluted or unnecessary. Each comes with `file:line`. The skill never edits code; what to fix is your call.
- **Optional PR text:** it offers to turn your final explanation into the PR's "What changed / Why", in your words.

## Commands you can use anytime

| say | does |
|---|---|
| `show map` | shows the ownership map |
| `harder` / `easier` | changes the difficulty |
| `just tell me` | explains the current question, then continues |
| `skip <point>` | drops a point; the verdict lists it as a blind spot |
| `ship anyway` | ends now and goes straight to the verdict |

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.

## Not yet included

- **A gap log:** saving what you got wrong, so `tutor` can drill those topics later.

## Credits

The questioning and grading style is adapted from [`tutor`](../tutor), which is based on Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) (MIT License, Copyright (c) 2026 Jane Street Group, LLC; see [`../tutor/LICENSE.md`](../tutor/LICENSE.md)).

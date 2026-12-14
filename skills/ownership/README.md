# ownership

Helps you actually own code before you ship it, especially when an agent wrote most of it and it went over your head. It either walks you through how a change works, or quizzes you on it until you can explain what it does, why it's built that way, and what could break.

The quizzing works like [`tutor`](../tutor), but the material is your code instead of a topic, and a session takes minutes instead of a whole course.

## Three modes

Your wording picks where it starts:

| you say | mode | what happens |
|---|---|---|
| "what does `parseToken` return?", "why is this line here?" | **quick** | a normal answer, then an offer to walk you through the whole change |
| "can u explain how this works", "walk me through what you built" | **teach** | the agent explains, point by point, with one quick check per point; ends with an offer to quiz you |
| "quiz me on this", "do I actually get this?", "make sure I own this" | **quiz** | you explain, the agent probes until you own it; ends with a verdict |
| "teach me Rust lifetimes" | not this skill | a general topic is [`tutor`](../tutor)'s job |

The tie-breaker is who's meant to talk: "explain" and "walk me through" mean the agent talks; "quiz", "test me" and "check my understanding" mean you do. When it can't tell, it starts one mode lighter and offers the next at the end, so it never has to ask first.

You can switch anytime: "quiz me" in the middle of teach mode, or "just explain it" in the middle of quiz mode.

## How a session goes

1. **Reads the code.** Teach mode covers the change built in the conversation, or your branch. Quiz mode covers your branch against its base branch, plus uncommitted work. Name a PR, commit range, files or an area ("how auth works here") to cover that instead. It also reads the surrounding callers and tests.
2. **Sizes it up and asks how well you know the area.** One line, which you can change:

   > 6 files, touches auth: 5 points, about 15 questions. Have you worked in src/auth before? (new / a bit / know it well)

   | change | ownership points | quiz questions, roughly |
   |---|---|---|
   | small and low-risk (about 50 lines or fewer, 1–2 files) | 1–2 | 3 |
   | medium | 3–5 | 8–12 |
   | large, or anything risky | 5–7 | 15 or more |

   **Counts as risky:** data writes, migrations or deletes; auth, permissions or secrets; money; concurrency; a public API other code depends on; infra, config or deploy; anything hard to undo.
3. **Splits it into ownership points.** One idea per point, not one file per point. For example: "how the picker gets effort levels", "the cache fallback", "why the retry is capped". It always includes the change's purpose and how it's tested.
4. **Walks you through it.** How much depends on how well you know the area:

   | you know the area | teach | quiz |
   |---|---|---|
   | new | background, idea, code | background, idea, code |
   | a bit | idea, code | idea |
   | well | idea, code | nothing, straight to the questions |

   The code comes in reading order (entry point first), not file order:

   ```text
   Point 2 of 4: the cache fallback

   Background: the picker asks the server for effort levels, which can take a second.
   Idea: it shows the cached list right away and swaps in the fresh one when it arrives.
   Code, in reading order:
     picker.ts:40-52    reads the cache
     picker.ts:88       falls back when the cache is empty
     picker.test.ts:30  tests the fallback

   Quick check: if the server is down and the cache is empty, what does the picker show?
   ```

   In quiz mode, the walkthrough covers what the code does and saves the why and what-breaks for the questions.

   **Teach mode ends here,** with a 3-sentence summary and an offer to quiz you. The rest is quiz mode.
5. **You explain first.** "In your own words: what does this change do, and why was it needed?"
6. **Questions about the real code.** Each one quotes actual lines. About half are debugging questions, because that's the skill that suffers most when an agent writes the code:
   - **predict:** what happens before you run it
   - **break:** what breaks if this line goes
   - **look:** where you'd look first if users reported a bug

   The rest ask why it's built this way, trace where a value comes from, cover an edge case, or name the test that would catch a regression.
   - **When you're wrong,** you don't get the answer. You get a narrower question until you find it yourself, or an explanation after 2–3 misses.
   - **When you're right,** it sometimes pushes back to check you can defend it.
7. **Final teach-back and verdict.** You explain the whole change in 3–5 sentences. Then you get either **"You own this"** or **"Not yet"**, with the blind spots listed.

## The ownership map (quiz mode)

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

## What you get at the end of a quiz

- **The verdict:** "You own this", or "Not yet" with each blind spot and its level.
- **Findings:** bugs the questions uncovered, plus **simplify candidates**, meaning code that was hard to explain because it's convoluted or unnecessary. Each comes with `file:line`. The skill never edits code; what to fix is your call.
- **Re-quiz entries:** every blind spot is saved for a re-quiz a few days later.
- **Optional PR text:** it offers to turn your final explanation into the PR's "What changed / Why", in your words.

## Re-quiz

Understanding fades, and being tested again a few days later is what makes it stick. Every blind spot from a quiz goes into `~/.ownership/log.md`, one line each, across all your repos. The file lives outside your repos, so it's never committed, and any agent can read it.

```text
2026-12-13 | /Users/you/Desktop/loopy | feat/effort-picker | cache fallback | 1/4 | src/picker.ts:88
```

Once an entry is 3 or more days old, it's due:

- **When you start ownership in that repo,** it offers the due entries first.
- **When you say "re-quiz me",** it goes through every due entry, in any repo. A tutoring skill may grab "re-quiz me" on its own, so `/ownership re-quiz me` is the sure way to start it.

Each entry gets 1–2 cold questions about the current code. Get it right and the entry is deleted. Get it wrong and you get a short explanation, and the entry comes back in another 3 days.

## Commands you can use anytime

| say | does |
|---|---|
| `show map` | shows the ownership map |
| `harder` / `easier` | changes the difficulty |
| `just tell me` | explains the current question, then continues |
| `no questions` | turns off the quick checks in teach mode |
| `quiz me` / `just explain it` | switches modes |
| `skip <point>` | drops a point; the verdict lists it as a blind spot |
| `ship anyway` | ends now and goes straight to the verdict |
| `re-quiz me` | re-quizzes every due entry in the log |

## Files

- [`SKILL.md`](SKILL.md): the instructions the agent reads.

## Credits

The questioning and grading style is adapted from [`tutor`](../tutor), which is based on Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) (MIT License, Copyright (c) 2026 Jane Street Group, LLC; see [`../tutor/LICENSE.md`](../tutor/LICENSE.md)).

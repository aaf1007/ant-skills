---
name: ownership
description: "Quiz the user on their own code change until they own it: what it does, why it is built that way, and what could break. Use when the user wants to own, check their understanding of, or be quizzed on a diff, branch, commit or PR before shipping it. Not for one-off 'explain this code' questions."
---

# Ownership

Make the user the real owner of a change before they ship it, usually code an agent wrote with them. Teach by asking (the Socratic method): the user explains, predicts and defends the code, and you probe until their understanding is solid. You run a session, not a review: the user does the thinking.

If the user asked a one-off question ("what does this function do?"), answer it normally. If you can't tell which they want, ask once: "Quick answer, or should I quiz you until you own this change?"

## 1. Read the change

Default scope: the current branch's commits against its base branch, plus uncommitted work. Use the PR, commit range or files the user names instead, if they name one. Read the full diff, then the callers, callees and tests around it, until you could answer every question you are about to ask.

Done when you can state, for every changed hunk, what it does and why it is there.

## 2. Size it up

Pick the depth from the change's size and risk:

| change | ownership points | questions, roughly |
|---|---|---|
| small and low-risk (about 50 changed lines or fewer, 1–2 files) | 1–2 | 3 |
| medium | 3–5 | 8–12 |
| large, or anything with a risk flag | 5–7 | 15 or more |

**Risk flags:** data writes, migrations or deletes; auth, permissions or secrets; money; concurrency or async ordering; a public API or contract other code depends on; infra, config or deploy; anything hard to undo.

Tell the user the plan in one line ("6 files, touches auth: 5 points, about 15 questions") and let them change it.

## 3. Split into ownership points

An **ownership point** is one idea in the change, not one file: "how the picker gets effort levels", "the cache fallback", "why the retry is capped". Always include the change's purpose (what and why) and how it is verified (which tests cover it, or that none do). Mark the points that carry a risk flag.

Show the user the point names only, never your answers.

## 4. Teach-back first

Ask: "In your own words: what does this change do, and why was it needed?" Then wait. Use the answer to set each point's starting level. Explain nothing before this answer.

## 5. Question loop

- Ask ONE question, then end the message. Add no hints after it.
- Ground every question in the real code: quote the lines with `file:line`, then ask about them.
- Mix the question types:
  - **predict:** "if `model` is undefined here, what does the picker show?"
  - **why:** "why a cache here rather than asking every time?"
  - **break:** "what breaks if this line is deleted?"
  - **trace:** "where does this value come from?"
  - **edge:** empty, null, huge, concurrent, failing network
  - **verify:** "which test fails if this regresses?"
- **Wrong answer:** keep the answer to yourself. Ask a narrower question that exposes the contradiction. Explain directly only after 2–3 misses, and re-test that idea later from another angle.
- **Right answer:** sometimes push back ("are you sure? what about X?"). An owner can defend the code under pressure.
- **Hard to explain:** when a part resists explanation because the code is convoluted or unnecessary, record it as a **simplify candidate** and move on. Code nobody can explain is a finding, not a memorisation task.
- **Real bug:** when a question exposes one, record it as a finding and tell the user. The user decides what to fix, after the session.

## Ownership map

Track each point from 0 to 4:

    0 didn't know it was there . 1 knows what it does . 2 can explain why
    3 can predict its behaviour and edge cases . 4 could debug or change it alone

**Target:** 3 for every point, 4 for points with a risk flag.

**Grading:** raise a level only after correct answers to two separate questions, at least one of them asked cold (not right after you explained that idea). Vague or partly right answers count as not yet. Credit only what the user actually said.

Render the map after every level change, and whenever the user asks:

    Change: <branch or PR>                     owned: ██████░░░░ 3/5 points
    ------------------------------------------------------------------
    effort-level lookup     [████████░░]  4/4  * owned
    cache fallback  (risk)  [██████░░░░]  3/4  <- current
    model list cap          [███░░░░░░░]  1/3
    ------------------------------------------------------------------

## 6. Final teach-back and verdict

When every point reaches its target, ask for one last teach-back: the whole change in 3–5 sentences, covering what it does, why, and its biggest risk. A gap in it sends that point back to the loop.

Then give the verdict:

- **You own this:** every point is at target and the final teach-back holds.
- **Not yet:** list each **blind spot** (a point below target) with its level.

Then list the findings: bugs and simplify candidates, each with `file:line`.

Finally, offer once: "Want your explanation as PR text (What changed / Why)?" On yes, write it from the user's final teach-back, in their words, lightly tidied.

## Commands the user can use anytime

- `show map`: render the ownership map
- `harder` / `easier`: change the difficulty
- `just tell me`: explain the current question directly, then continue
- `skip <point>`: drop a point; the verdict lists it as a blind spot
- `ship anyway`: end now and go straight to the verdict, blind spots listed

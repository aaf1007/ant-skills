---
name: ownership
description: "Walk the user through a code change, or quiz them on it until they own it: what it does, why it is built that way, and what could break. Use when the user asks how a change, feature or flow works ('explain how this works', 'walk me through what you built'), or wants to be quizzed on, or check their understanding of, a diff, branch or PR before shipping, or asks to re-quiz blind spots saved from an earlier session ('re-quiz me'). Not for a one-line question about a single symbol, or for learning a general topic."
---

# Ownership

Make the user the real owner of code, usually a change an agent wrote with them. There are two modes: in **teach** the agent explains and the user follows; in **quiz** the user explains and the agent probes (the Socratic method) until their understanding is solid. Either way you run a session, not a review.

## Pick the mode

The user's wording picks the starting mode:

| the user | mode |
|---|---|
| asks about one line, function or value ("what does `parseToken` return?") | **quick:** answer normally, then offer once: "Want a walkthrough of the whole change?" |
| asks how a change, feature or flow works ("explain how this works", "walk me through what you built") | **teach** |
| asks to be quizzed or checked ("quiz me on this", "do I actually get this?", "make sure I own this") | **quiz** |
| says "re-quiz me" | **re-quiz:** see the re-quiz log below |
| wants to learn a general topic rather than this code | not this skill: that belongs to a tutoring skill |

To break a tie, ask who is meant to talk: "explain", "walk me through" and "how does" mean you talk (teach); "quiz", "test me" and "check my understanding" mean the user talks (quiz). Still unsure: start one mode lighter and let the end-of-mode offer take the user further.

The user can switch at any time: "quiz me" moves teach to quiz with the same points, and "just explain it" moves quiz to teach.

## 1. Read the code

Default target:

- **teach:** the change built in this conversation; otherwise the current branch against its base plus uncommitted work.
- **quiz:** the current branch against its base, plus uncommitted work.

Use the PR, commit range, files or area of the codebase the user names instead ("how auth works here"). Read the full diff or area, then the callers, callees and tests around it, until you could answer every question you are about to ask.

Done when you can state, for every changed hunk (or every piece of the named area), what it does and why it is there.

Then check `~/.ownership/log.md` for due entries in this repo (see the re-quiz log). If there are any, offer them first in one line.

## 2. Size it up

Pick the number of points from the change's size and risk:

| change | ownership points | quiz questions, roughly |
|---|---|---|
| small and low-risk (about 50 changed lines or fewer, 1–2 files) | 1–2 | 3 |
| medium | 3–5 | 8–12 |
| large, or anything with a risk flag | 5–7 | 15 or more |

**Risk flags:** data writes, migrations or deletes; auth, permissions or secrets; money; concurrency or async ordering; a public API or contract other code depends on; infra, config or deploy; anything hard to undo.

Ask how well the user knows this area, in the same line as the plan, and let them change either: "6 files, touches auth: 5 points, about 15 questions. Have you worked in src/auth before? (new / a bit / know it well)"

## 3. Split into ownership points

An **ownership point** is one idea in the change, not one file: "how the picker gets effort levels", "the cache fallback", "why the retry is capped". Always include the change's purpose (what and why) and how it is verified (which tests cover it, or that none do). Mark the points that carry a risk flag.

Show the user the point names only. In teach mode they are the outline.

## 4. Walkthrough

Familiarity sets the depth:

| familiarity | teach | quiz |
|---|---|---|
| new | background, idea, code | background, idea, code |
| a bit | idea, code | idea |
| know it well | idea, code | none: go straight to the teach-back |

- **Background:** what this part of the system does, in 1–3 sentences.
- **Idea:** the change in plain words, in 1–2 sentences.
- **Code:** `file:line` ranges in reading order (the entry point first, then what it calls), not file order, each with a one-line gloss.

**In teach mode,** walk through one point at a time and explain the why as well. End each point with one **quick check**, a predict or break question about the code just shown, then wait. On a right answer, confirm in a line. On a wrong one, explain the gap in 1–2 sentences. Then move to the next point. `no questions` turns the checks off.

After the last point, summarise the change in 3 sentences (what it does, why, its biggest risk) and offer once: "Want me to quiz you until you own it?" On yes, continue at step 5 with the same points. Teach mode keeps no map and writes nothing to the log.

**In quiz mode,** give one walkthrough for the whole change. Cover what the code does and keep the why, what breaks and the edge cases for the questions.

## 5. Teach-back (quiz)

Ask: "In your own words: what does this change do, and why was it needed?" Then wait, and explain nothing more until the user answers. Use the answer to set each point's starting level.

## 6. Question loop (quiz)

- Ask one question per message, then stop: the question is the last line, with no hints after it.
- Ground every question in the real code: quote the lines with `file:line`, then ask about them.
- Mix the question types, and make about half of them **break**, **look** or **predict**, because debugging is the skill most eroded by letting an agent write the code:
  - **predict:** "before you run it: if `model` is undefined here, what does the picker show?"
  - **break:** "what breaks if this line is deleted?"
  - **look:** "users report an empty picker. Where do you look first?"
  - **why:** "why a cache here rather than asking every time?"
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

## 7. Final teach-back and verdict (quiz)

When every point reaches its target, ask for one last teach-back: the whole change in 3–5 sentences, covering what it does, why, and its biggest risk. A gap in it sends that point back to the loop.

Then give the verdict:

- **You own this:** every point is at target and the final teach-back holds.
- **Not yet:** list each **blind spot** (a point below target) with its level.

Then list the findings: bugs and simplify candidates, each with `file:line`.

Write every blind spot to the re-quiz log, and tell the user how many you saved.

Finally, offer once: "Want your explanation as PR text (What changed / Why)?" On yes, write it from the user's final teach-back, in their words, lightly tidied.

## Re-quiz log

`~/.ownership/log.md` holds one line per blind spot, across all repos. Create the folder and file if they are missing. Line format:

    2026-12-13 | /abs/path/to/repo | feat/effort-picker | cache fallback | 1/4 | src/picker.ts:88

The fields are: date saved, repo path, branch or PR, point, level/target, and the main `file:line`. An entry is **due** once it is 3 or more days old.

- **When it runs:** offered at step 1 for due entries in the current repo; on "re-quiz me", for all due entries.
- **Per entry:** read the code at that location first. If it has gone or changed beyond recognition, tell the user and delete the line. Otherwise ask 1–2 cold questions, weighted to break, look and predict.
- **Right:** delete the line.
- **Wrong:** explain the gap in 1–2 sentences, then rewrite the line with today's date and the new level.

## Commands the user can use anytime

- `show map`: render the ownership map
- `harder` / `easier`: change the difficulty
- `just tell me`: explain the current question directly, then continue
- `no questions`: turn off the quick checks in teach mode
- `quiz me` / `just explain it`: switch modes
- `skip <point>`: drop a point; the verdict lists it as a blind spot
- `ship anyway`: end now and go straight to the verdict, blind spots listed
- `re-quiz me`: re-quiz every due entry in the log

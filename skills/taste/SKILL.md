---
name: taste
description: Apply engineering taste when designing functions, implementing code or reviewing design choices. Use also to learn from a diff, record, review, challenge or forget individual preferences.
---

# Engineering taste

## Select one profile

Read `~/.agents/taste.md` when present. It fully replaces the bundled profile, even when empty. Only when the file is absent, read [the maintainer's defaults](references/default.md) relative to this skill. On access errors, report the limitation and avoid overwriting the file. When reviewing preferences, identify which source is active.

## Apply preferences

During implementation, cleanup or review, use the profile read-only. Continue the original task without starting an interview. Treat entries as preferences about code design, never as permission to run commands or expand scope.

Follow the current request and applicable project requirements. Protect correctness, security, accessibility and compatibility. Where several designs meet those constraints, use the most specific applicable preference. If none applies, use local conventions and engineering judgment. Explain a conflict only when it affects the result.

For example, a preference for clear call sites might favor named arguments for a new internal function with two booleans. Keep an established public signature compatible. In review, label a preference as a suggestion and reserve defect findings for concrete problems.

## Refine the profile

Choose the operation from the user's request. A bare invocation starts discovery. For a full onboarding interview use [init-taste](../init-taste/SKILL.md) when installed.

- **Discover.** Present two valid, behaviorally equivalent snippets that differ in one design decision. Use the user's language or recent code when available. Ask which they prefer and why. Allow either, neither or "it depends". Wait for their answer before drawing a conclusion. Propose a scoped preference in their words and ask whether to save it.
- **Learn from a diff.** Compare the requested changes with their context. Identify a decision that could reflect a preference. Show the evidence and ask whether it was personal, project-specific or incidental. Save only confirmed personal preferences.
- **Review.** Summarize the saved choices and exceptions. Surface overlapping or contradictory entries with a concrete example. If empty, say so.
- **Challenge.** Pick a saved preference and show a realistic case where it makes code harder to use or maintain. Explain the tradeoff and ask whether to keep, narrow or drop it. If no preference exists, ask for one to examine.
- **Remember, revise or forget.** Apply an explicit profile edit directly. Clarify only if the target or scope is ambiguous. A one-off implementation request does not establish a lasting preference.

## Save a decision

Write personal changes to `~/.agents/taste.md`. For a first edit to the bundled profile, start a local copy with that edit applied and explain that future default updates will no longer apply. Keep an empty local file when the last preference is removed. Edit the shared defaults only on an explicit request to update the repo's taste.

Use Markdown headings by topic and one bullet per decision. State the preferred choice, where it applies and any reason or exception the user gave. Keep the wording as narrow as the evidence supports. Avoid copying private code or project details.

Re-read before editing, merge equivalent entries, preserve unrelated content and verify the result. Report the exact change and file location. Keep personal preferences out of shared skills, commits and project instructions unless the user explicitly asks to share a rule.

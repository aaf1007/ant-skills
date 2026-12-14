---
name: init-taste
description: Interview someone to build their own engineering taste profile. Use when they ask to initialize, personalize or rebuild their coding preferences through a guided interview.
---

# Initialize engineering taste

Start only when asked for a profile interview. Explain that the saved profile replaces the bundled defaults across projects. Read `~/.agents/taste.md` if it exists. If it does, refine it in place unless the user asks for a fresh start. If reading fails for any reason other than absence, report it and avoid writing.

## Interview

Use the user's usual language and examples from their work when available. Otherwise ask which language to use. Keep the bundled author's opinions out of the questions.

1. Start with one concrete decision. Show two short, plausible implementations with the same behavior. For example, compare a timeout expressed as `timeoutMs` with a typed duration. Ask which they would merge and why. Accept a third option, indifference or a skip.
2. Stress-test the reasoning. Change one constraint, such as a public API, an additional caller or an expensive failure. Ask whether the answer changes. If they say "it depends", find the boundary. Distinguish personal judgment from a team requirement.
3. Reflect the decision back as a scoped rule in their language. Include the rationale and exception when known. Let them correct it. If two answers conflict, show the conflict in one example and let the user resolve it.
4. Move to the next independent decision. Explore function signatures and call sites, abstraction and duplication, control flow, error handling, comments and testing. Prioritize topics that matter to the user. Skip settled topics. Keep each round short and wait for answers before choosing follow-ups.

For example, if they prefer named arguments for two adjacent booleans, try a single obvious argument such as `setVisible(true)`. Find out whether the preference concerns all booleans or only ambiguous calls.

## Finish

Stop questioning when the user wants to finish or the relevant topics are settled. On cancellation leave the profile untouched. If nothing was learned, finish without creating a file.

Show the proposed profile or changes, including any removals. Group decisions by topic with one Markdown bullet per preference. Exclude skipped topics, unconfirmed inferences, private code and project details. Ask whether to save this version.

After confirmation, recheck the file for concurrent edits. Reconcile any conflicts with the user before writing. Preserve unrelated content. Create the parent directory if needed, save only to `~/.agents/taste.md` and verify the saved content. Leave the bundled defaults and project instructions untouched. Report the path and explain that `taste` can refine individual choices later.

---
name: unslop-code
description: Simplify a code diff after implementation, before committing, or when asked to clean up code or remove AI slop. Remove unnecessary complexity while preserving behavior and project conventions.
---

# Unslop code

Identify the requested behavior. Follow applicable repository instructions when present. The principles below apply even in a new project with no instructions, examples or tests.

Use the caller's file and hunk selection. Otherwise inspect staged and unstaged changes and relevant new files for the current task. After implementing a feature, limit automatic cleanup to your own changes. For review-only requests, report suggestions without editing.

## Separate cleanup from personal taste

Read `~/.agents/taste.md` if present, even if empty. Only if absent, use the [bundled taste defaults](../taste/references/default.md) when installed. If neither is available, continue with engineering principles alone. Use the selected profile read-only for coding preferences. Skip interviews during cleanup.

- **Concrete complexity.** Apply the engineering checks below. Preserve deliberate choices that serve a recorded purpose.
- **Preference among valid designs.** When the request and project requirements allow either design, apply the relevant preference within the selected changes. Keep public contracts intact and avoid unrelated churn. Describe these edits as preferences in the report.
- **Unrecorded style disagreement.** Leave the code alone. In review-only mode, distinguish optional suggestions from defects.

## How to judge a change

Treat code as slop when it adds a concrete cost to understanding, changing or testing the program without serving a current purpose. Check the requirements, language guarantees and any available callers, tests and nearby code. Use local conventions for style. A repeated pattern can still have a design flaw.

- **Correctness comes first.** Trace normal inputs, edge cases and failures. Preserve observable results, side effects and resource lifetimes. Report suspected bugs separately when fixing them would change behavior.
- **Keep the design proportional.** Choose the simplest design that meets today's requirements. A single-use function can earn its place by naming a domain rule or isolating I/O. A forwarding function that only renames another call adds a step to trace.
- **Keep related decisions together.** Give each rule one place to change. Share code when the same requirement drives both uses. Keep similar-looking logic separate when the rules can evolve independently.
- **Make behavior easy to follow.** Prefer precise names, explicit dependencies and visible control flow. Keep an intermediate variable if it explains a condition or prevents repeated work.

For each edit, identify the concrete cost or applicable saved preference and check why both versions behave the same. Fewer lines or suspected AI authorship alone never justify an edit. If the evidence is insufficient, leave the code alone. A clean diff needs no edits.

## Cleanup checklist

1. Reuse an existing helper when its contract matches, including error and empty-input behavior. Prefer an existing dependency or standard library function over a new dependency for a trivial operation.
2. Remove speculative options, pass-through wrappers and unused abstractions. Keep boundaries that enforce policy, isolate side effects or support real callers.
3. Flatten needless nesting and simplify boolean branches. Preserve evaluation order, short-circuiting and return types.
4. Remove redundant guards or casts only when callers and runtime guarantees prove them redundant. Keep validation at trust boundaries, authorization checks, error reporting, cleanup and retry behavior.
5. Use local domain names and idioms. Delete comments that repeat the code. Keep explanations of intent, constraints and surprising edge cases.
6. Simplify test setup and mocks where the same assertions can exercise observable behavior. Preserve coverage of failures and edge cases.

Keep public contracts, unrelated edits and staging intact. Skip generated files and broad formatting changes. Leave uncertain edits alone and flag the specific uncertainty.

## Finish

Inspect the resulting diff for accidental changes. Run available lint, type checks and tests after editing. When a calling workflow verifies the result immediately afterward, use that verification step once. If no checks exist, compare representative inputs and failure cases before and after the edit where safe. State what you could only verify by inspection. Summarize meaningful edits, outstanding risks and check results in the final report. Leave staging, commits and pushes to the calling workflow.

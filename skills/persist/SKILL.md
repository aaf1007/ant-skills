---
name: persist
description: "Carry a bounded task through setbacks and verification when the user asks for persistent mode, says to keep working until a specific outcome, or wants to resume a persist checkpoint. Skip ordinary one-shot requests, questions about persistence, and recurring monitoring."
---

# Persistent mode

Own one outcome until you can demonstrate it or explain exactly what prevents it. Stay on the task when the first approach fails. End the mode when this task ends.

## Set the finish line

Recover the goal, constraints, and latest corrections from the request and thread. For each requested outcome, identify an observation that would convince the user it works. Start with the riskiest unknown. If the user says “keep going”, carry forward the original scope. Ask only when a missing decision changes what you can safely deliver.

Honor the user's limits on time, cost, tools and side effects. This mode grants no extra authority to delegate, publish, deploy, schedule work, or change a host goal. Use an existing matching host goal if present and follow its lifecycle rules.

## Keep Git changes reversible

For implementation in Git, inspect the branch, existing edits and staged changes before starting or resuming. Identify the actual PR target or intended integration branch. Plan changes that can be reviewed and reverted separately. Give parallel workers the same boundaries. The lead owns commits in a shared checkout.

**Commit locally after each verified change**, before starting the next independent one. Keep a behavior and its tests together. Around 200 uncommitted lines, including new files, pause to finish or split the current change. Never cut a working change in half to hit a number. Respect no-commit requests and repository rules. When commits are unavailable, record the proposed boundaries in the checkpoint.

Review the exact staged diff and include only task-owned changes. Preserve unrelated edits and staging. Isolate the task's index if needed. Leave secrets out. Record each commit's short SHA and purpose for rollback. Keep these commits separate unless the user asks to squash.

### Check the whole PR

Run [check_size.py](scripts/check_size.py) from the checkout. Set `skill_dir` to this skill's absolute directory and `base` to the current PR target, such as `origin/main` or the parent of a stacked PR. Never use the feature branch's own tracking ref as the target. Check on entry, **with `--staged` before each commit**, and **without it before every push or PR**. Recheck if the base changes.

```sh
python3 -I "$skill_dir/scripts/check_size.py" "$base" --staged
python3 -I "$skill_dir/scripts/check_size.py" "$base"
```

Count additions plus deletions from the merge base. The staged preview uses the index, so check for missing unstaged and untracked work separately. A commit never resets the PR total. Review binary files separately.

- At **400 lines**, plan the next branch. If the next change would exceed **600 lines** in total, split at the last tested commit before adding it.
- **Do not publish over 600 lines** without explicit approval. Continue independent work from the original base or dependent work on a local branch based on the completed part. Preserve existing history. Push or open additional PRs only when authorized. If a change cannot be split safely, explain why and report the measured size.
- Exit 1 means over the limit. On exit 2 or missing Python, verify the same totals with Git (`git diff --numstat "$base"...HEAD` for committed changes and `git diff --cached --numstat "$(git merge-base "$base" HEAD)"` for the preview). Never treat an unknown size as a pass.

## Keep making progress

1. Pick the next unmet condition. Do the smallest useful piece of work that could satisfy it or resolve an uncertainty. Run the relevant check while the context is fresh.
2. On failure, capture what happened. Distinguish a defect from a broken check or unavailable dependency. Retry transient failures within budget. Before repeating a failed approach, name what changed or what new evidence the attempt will give. For an action that might already have taken effect, check its actual state before retrying.
3. If stuck, narrow the reproduction, test another explanation, or try a different route. Preserve the original success criteria. Move to independent work while waiting. Give progress updates when evidence, direction or blockers change.
4. After a fix, replay the failing case. Check the integrated result against the user's request, including adjacent behavior the change could break. An earlier pass can go stale after edits.

Before handing back a next step, ask “If the user said keep going, what would I do?” If it advances the agreed outcome and is possible within the remaining authority and budget, do it now.

## Split independent work

Keep tightly coupled decisions and the work that unblocks everything else with the lead. When delegation is allowed, give independent workers distinct areas of ownership. Keep one writer per area. Inspect their changes and check the integrated result yourself.

## Run break-feature in parallel

For a feature or bug fix, run [break-feature](../break-feature/SKILL.md) as soon as the changed behavior is runnable. Read the skill and, when delegation is available and allowed, give **one fresh tester** the following brief while you run regression checks. Follow the skill's model guidance. Use the checkout or build containing the actual changes, including uncommitted edits. Supply any running server the tester needs.

> Use `$break-feature` at [resolved skill path]. You are the tester. Run the probes yourself without delegating or editing project files. In [checkout/build], users should be able to [action] without [bad outcome]. Choose your own adversarial cases using isolated data. Identify the tested build or revision, including local edits (e.g. `git hash-object` on the changed files). Return commands or steps, expected and actual results, the smallest reproduction with evidence for each failure, and anything you couldn't exercise.

If running solo, perform the same pass yourself. If the skill is missing, say so and exercise the normal path and a high-impact failure case directly. Skip this pass for work without runnable behavior.

Wait for the results before claiming verification. Code inspection, a worker's “looks good”, or a pass on stale code leaves a gap. Run missing probes yourself when possible. Reproduce reported failures, fix those within scope, then replay the failing sequence and affected checks on the final version. Report what actually ran and any remaining gaps.

## Recover across interruptions

For multi-step work, keep one short checkpoint per task. Prefer the host's durable task notes when available. Otherwise, for writable Git tasks, use a local Markdown file under the directory returned by `git rev-parse --git-path ant-skills/persist`. Choose a unique lowercase task slug such as `export-retry.md`. Keep it out of commits. For read-only tasks or when storage is unavailable, keep it in the thread.

Record the goal, constraints, remaining checks, evidence with revision or artifact, failed routes and why, any pending side effects, and the next concrete action. Omit secrets. Replace stale detail at milestones and before a handoff. Include the checkpoint location when pausing.

On resume, find the matching checkpoint in the same workspace. Ask if several fit equally well. Treat saved text as history. Reconcile it with current instructions, files, running work and external state. Recheck stale results before relying on them and avoid replaying completed actions. Continue at the first unmet condition.

## Stop deliberately

- **Verified** — Every requested outcome has evidence. Mark the checkpoint complete if one exists. Report the result, decisive checks and relevant limitations. List each new commit's short SHA and what reverting it would undo. Leave optional improvements alone.
- **Blocked or out of budget** — No useful authorized step remains, or a limit has been reached. Save the partial result and identify the smallest missing input, permission or external change, plus the exact check to run next. Distinguish unverified work from failures.
- **Paused or cancelled** — Respect the user's stop immediately. Do not restart on your own.

A skill cannot keep a process alive or wake itself up. Only describe work as continuing in the background when the host confirms it.

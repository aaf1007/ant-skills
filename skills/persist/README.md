# persist

Use persistent mode when you know what you want finished and want the agent to work through setbacks without waiting for “keep going” after each step.

```text
$persist Fix duplicate exports on retry. Reproduce it, fix it, and verify
that retrying creates exactly one file. Keep the changes local.
```

## Smaller commits and PRs

For Git work, `persist` makes a local commit after each verified change so you can revert one behavior and its tests together. For example, a retry fix and a separate change to the export progress indicator get separate commits. The final summary lists each commit and what it changed. Say “leave the changes uncommitted” to opt out.

| Changed lines | What happens |
|---|---|
| 200 in progress | Check whether the current change can be finished or split. |
| 400 across the PR | Plan where the next PR should start. |
| Over 600 across the PR | Split the work before publishing. An indivisible change needs explicit approval to exceed the limit. |

The [size check](scripts/check_size.py) counts additions and deletions against the PR's merge base, including earlier commits. It previews the staged snapshot before a commit and checks the committed branch before publishing. It runs during `persist` and installs no Git hooks. Publishing still needs your permission.

## Parallel testing

Once a feature or fix runs, the lead sends one fresh agent to run [break-feature](../break-feature) while the lead runs regression checks. For the export example, the tester might interrupt a save and retry before the first write finishes, then count the files on disk.

The lead checks the tester's evidence, reproduces failures, fixes issues within scope and reruns the failing cases on the final version. You'll see what ran and what remains untested.

## Start or resume

Use `$persist` in Codex, `/persist` in Claude Code, or ask for persistent mode. Include the outcome, any limits, and how you'll know it worked. You can change direction or stop at any time.

```text
$persist Resume the export retry fix in this checkout.
```

For longer tasks the agent keeps a short checkpoint in the host's task notes or, for writable Git work, under `git rev-parse --git-path ant-skills/persist`. Local checkpoints stay in that checkout. With only chat history, resume in the same thread or bring the handoff to the next one.

## Requirements

Install [break-feature](../break-feature) alongside `persist` for the full testing workflow. Parallel testing needs permission to delegate and a worker that can access the changes. When working solo, the lead runs the probes itself. If the skill is missing, the lead still checks the normal path and a high-impact failure case.

The skill can't restart a stopped session. Automatic continuation needs support from the host.

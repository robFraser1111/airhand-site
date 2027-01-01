---
name: check-before-done
description: Use before saying a task is done, before opening or updating a pull request, and before marking a PR ready. Runs the repo's check command, one targeted repro, and a full diff read, and reports real output.
metadata:
  source: Lead Developer shared
  version: 1.0.0
---
# Check before done

Do all four steps before you say "done", open or update a PR, or mark one ready.

1. **Run the repo's check command.** It is named in `AGENTS.md` (usually `npm run check` or `./scripts/check.sh`). Every step must pass.
2. **Run one repro for the exact change.** A targeted test, a `curl` against the route, a script, or a screenshot of the screen you changed. "The suite passes" is not proof that the requested change works.
3. **Read the full diff** (`git diff origin/<base>...HEAD`). Remove stray edits, debug code, secrets, and files unrelated to the task.
4. **Paste the evidence** in your final message or PR body: the tail of the check output (pass/fail counts), the repro command and its output, and a one-line diff summary.

## When something can't run
- Say exactly which step could not run and why (missing service, no simulator, blocked CI, no network).
- Never claim a check passed if you did not see it pass. "Not run" is an acceptable answer; a guess is not.
- A blocked or skipped hosted CI run is not a green check. Report the local result and say CI is unverified.

## Failing on pre-existing problems
If the check fails on something your change did not touch, show the failing output, say it fails on `main` too (prove it by running the check on `main`), and don't hide it by weakening or skipping tests.

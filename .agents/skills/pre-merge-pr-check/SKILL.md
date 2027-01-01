---
name: pre-merge-pr-check
description: Use before merging, or recommending a merge of, any pull request in this repo, or before applying a database migration.
metadata:
  source: Lead Developer shared
  version: 1.0.0
---
# Pre-merge PR check

Run this before merging any PR, or before saying a PR is ready to merge.

## 1. Is this PR allowed to merge?
- **Feature and user-visible PRs need Fraze's explicit OK** in his own words. An agent saying he agreed is not approval.
- **Nothing merges just because CI is green.** If no one with authority has said "merge", don't.
- **Respect holds:** any PR labelled or described as do-not-merge, draft, or waiting for Fraze's test stays unmerged.
- **Other people's PRs** (collaborators, Dependabot) are not yours to merge, rebase or close unless asked.
- If unsure, don't merge. Say what the PR is and ask.

## 2. Is it actually ready?
- Checks are green on the **latest head commit**, not an older one. A blocked or skipped hosted run is not green; use the local check output instead and say so.
- The repo's check command (see `AGENTS.md`) ran and passed; note the test count.
- New behaviour has tests that fail without the change.
- No unresolved review comments or merge conflicts; the branch is up to date with its base.
- The PR is not a draft (or is being un-drafted on purpose).
- The diff matches the PR description: no unrelated files, secrets, debug code, or lockfile churn.

## 3. Database migrations
- The migration is in the repo and reviewed in the PR; it is idempotent or guarded where possible.
- It was applied to a local or preview database first, and the app's checks pass against it.
- You know how to roll it back. Destructive changes (drops, renames, data rewrites) need Fraze's explicit OK.

## 4. After merging
- Confirm the merge commit is on the base branch and the deploy (if any) succeeded.
- Delete the head branch if it's yours.
- Report the merge commit hash and test count.

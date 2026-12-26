---
name: using-git-worktrees
description: Create an isolated Git worktree for planned development when requested.
---

Inspect the repository root, status, current branch, git worktree list and project guidance. Confirm the intended base and branch. Prefer an established location. For in-repo paths confirm git check-ignore covers the destination before use. Otherwise choose an approved external location. Avoid overwriting existing branches or directories.

Use git worktree add -b <new-branch> <path> <base> for a new branch or git worktree add <path> <existing-branch> for an available one. Quote actual paths. Verify root and revision in the new tree. Check required design files are present. Follow project setup and run baseline checks. Report pre-existing failures and use the new absolute root for subsequent commands. Preserve the original tree.

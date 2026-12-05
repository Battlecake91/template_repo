# Git, CI and release

Verify branch, HEAD, worktree, remotes, relevant ignored files and concurrent changes. Follow project branch policy; default to scoped feature/* and fix/* branches, reuse a suitable branch. Experiments are isolated. Do not create additional worktrees, stash or discard user work, reset, force-push or rewrite history without approval.

Review full diff before each commit; every substantive hunk must be justified. Stage only intended files; exclude secrets, generated caches, private traces, local configs and transient builds. Commit cohesive code/tests/docs together. Check HEAD again before writing. Respect concurrent writers and reject non-fast-forward conflicts instead of overwriting them.

Run applicable preflight and CI. A passing CI is not live acceptance. Report actual SHA, branch, PR and test result. Merge only with required approval. Commit, push, merge, tag, release and deployment are separate actions. No version bump, release tag or publishing without authorization; tags may automatically trigger releases. Track release artifacts only under explicit project policy. Prefer reproducible builds and distinguish test artifacts from published releases.

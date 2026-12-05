# Work-in-progress and handoffs

For substantial unfinished work, create docs/work-in-progress/<topic>.md using the [WIP template](../work-in-progress/README.md). Keep a single authoritative topic state, not an append-only diary.

Update after substantive changes and before switching agents/chats. A fresh implementation agent reads only the relevant handoff, verifies branch/HEAD and actual source, continues settled decisions, and does not ask the owner to repeat known choices. Put the next independently actionable step near the top.

Include exact goal, allowed scope, accepted baseline, branch/commits, current status, protected decisions, evidence, rejected approaches, actual test results, failures, permissions, rollback and out-of-scope findings. Distinguish source, runtime and deployment state. Handoff does not renew authorization.

When finished, move lasting knowledge to canonical docs, reconcile TODO/status and remove the WIP file. Do not delete the sole evidence of an unresolved decision.

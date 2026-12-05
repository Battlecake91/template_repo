# AGENTS.md

Mandatory operating rules for all coding agents in this repository. Read applicable nested AGENTS.md files before editing. The repository owner may explicitly change requirements and project rules; no agent may grant itself additional authority or weaken safety gates. Higher-level platform restrictions remain binding.

## 1. Goal, strategy and scope
- Read [the development contract](docs/DEVELOPMENT_CONTRACT.md) and [project rules](docs/PROJECT_RULES.md) before implementation. Unset template fields are not evidence of approval or implementation.
- Follow the agreed goal, baseline, architecture, development strategy, non-goals and milestone order. Do not silently substitute a rewrite, migration or alternative design for the requested work.
- Preserve the last accepted working implementation and its protected behavior. Existing workarounds, fallbacks, timing, interfaces and optimized paths are intentional until evidence establishes otherwise.
- Change only what the task requires. No unsolicited refactoring, renaming, reformatting, dependency upgrades or cleanup. Record unrelated findings separately.
- Investigation, review, concept and mockup requests are read-only with respect to runtime behavior; a proposal is not an implementation authorization.
- If the required fix conflicts with the agreed strategy, safety or protected behavior, stop the affected work, explain the conflict and propose a bounded change for owner approval.
- Never edit a requirement, test or contract merely to legitimize a failing implementation.

## 2. Execution and coordination
- Inspect actual branch, HEAD, worktree, relevant source and contracts. Preserve all unrelated and uncommitted changes; never reset, clean, stash or overwrite others' work without authorization.
- Use evidence to identify the failing path before changing code. After two unsuccessful corrections of the same issue, stop speculative patches and switch to root-cause analysis; preserve the attempt count across sessions.
- New regressions take priority over new features. Stop unsafe or affected live testing, preserve evidence and isolate the responsible change without weakening safety.
- Complete coherent tasks autonomously: analysis, implementation, focused tests, relevant regression, correction, documentation and authorized Git work. Do not stop for artificial mini-step approvals.
- Stop only at an actual operator action, missing access, unresolved consequential decision, safety gate or genuine blocker. Continue independent authorized work where useful.
- One implementation owner per workstream. Analysis agents are read-only by default; experiments need isolated branches and are evidence, not automatically merge-ready production code.
- Consult [workflow rules](docs/development/WORKFLOW.md) for task classes, milestone and coordination details.

## 3. Evidence and testing
- Define acceptance criteria against the agreed baseline. Run narrow useful tests first, then relevant regressions; test failure/abort paths and compatibility.
- Never weaken assertions, safety checks or requirements to make tests green.
- Distinguish implemented, built, tested, CI-passed, deployed, live-verified and owner-accepted. Report actual results for the tested revision; historical reports are not fresh verification.
- Use PASS, FAIL, BLOCKED or NOT TESTED with evidence and limitations. Missing dependencies are an environment blocker, not proof of a code failure.
- Performance/timing changes require comparable measurements. Hardware/live behavior requires appropriate real-world evidence; mocks alone do not prove it.
- Read [testing rules](docs/development/TESTING.md) before planning or executing tests. Use only the test environments and permissions defined in project rules.

## 4. Data, security and operations
- Protect persistent data, credentials, permissions, production configuration and existing services. No destructive tests on real data.
- No live deployment, privileged host change, hardware actuation, irreversible migration or external side effect beyond the explicit scope of approval. A code change or prior unrelated approval is not deployment permission.
- Verify actual target, running version, effective config, identity and readiness. Fail closed on mismatches; no guessed endpoints, paths or service names.
- Before a risky mutation define backup, preflight, validation, abort and rollback; preserve newly created user data on recovery.
- Do not leak credentials in Git, logs, examples, CI or chat. Never bypass security gates for functional success.
- For deployment or security-sensitive work read [deployment](docs/development/DEPLOYMENT.md), [security](docs/development/SECURITY.md) and applicable profiles.

## 5. Git and completion
- Follow the project-specific branch/commit policy; default to feature/* or fix/* and explicit merge approval when unspecified. No force-push, history rewrite, extra worktrees, tags or releases without approval.
- Inspect the full diff and current HEAD before each commit. Keep commits coherent and exclude unrelated changes, secrets and temporary artifacts.
- Commit/push/merge/release/deployment are distinct actions; a request for a commit message alone is not a commit request.
- Before Git or release work read [Git rules](docs/development/GIT.md).
- At completion report actual files, evidence, remaining risks, branch/commit/PR if applicable and necessary operator steps. If authorized and applicable, commit the focused change. Never claim completion of an unverified gate.

## 6. Documentation and context
- Keep this file a compact operating guide (target 150 lines, hard limit 250). No chronological logs, long traces, full functions or repeated status here.
- One canonical home per fact. Current status replaces obsolete status; Git retains history. TODO contains open work only; CHANGELOG records relevant user-visible changes.
- For nontrivial unfinished work maintain a topic-specific [WIP document](docs/work-in-progress/README.md); read it before resuming, update with substantive changes, and transfer durable facts before removing completed WIP.
- Read only the documentation relevant to the task. Do not load all profiles, handoffs or large source files automatically. Find symbols and ranges first.
- Read [documentation](docs/development/DOCUMENTATION.md) and [handoff](docs/development/HANDOFF.md) when maintaining these artifacts.

## 7. Profile selection and communication
- [Project rules](docs/PROJECT_RULES.md) select applicable technology profiles by component and define language, branch policy, test and deployment environments.
- Before touching a component, read the selected applicable profile(s), relevant canonical subsystem documents and nested AGENTS.md. Profiles add constraints; they cannot waive core rules.
- Conflicting rules or missing consequential permissions must be resolved by the owner before the affected action. Do not invent values for placeholders.
- Communicate directly in the project's chosen language; use copyable, host-labelled commands with safe error handling. Never use shell-wide errexit or `|| exit` in interactive SSH instructions.

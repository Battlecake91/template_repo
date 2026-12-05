# Project rules

Complete with the owner. Use explicit values or "not applicable"; TBD means unknown, not authorized. These settings specialize the core contract; they cannot weaken core scope, data, evidence or safety rules.

| Setting | Default / project value |
| --- | --- |
| Owner communication | German (default) |
| Code, documentation, commits | English (default) |
| Default branch | Actual repository default; verify |
| Branch strategy | feature/* and fix/*; direct default-branch work only if explicitly configured |
| Commit / push authority | Within assigned code task only where authorized; otherwise report pending |
| Merge / release authority | Explicit owner approval |
| Test method | Risk-based; test-first if required for component |
| Test environments | Isolated by default; actual targets TBD |
| Live test permission | Explicit scope and target; no live writes by default |
| Deployment / host changes | Explicit approval; target and rollback TBD |
| Agent roles | Single implementation owner per workstream; analysis read-only by default |
| WIP policy | Topic-specific files in docs/work-in-progress/ |
| Generated/release artifacts | Exclude temporary outputs; tracked release outputs only by explicit policy |
| Production paths / service identities | TBD; verify live before use |

## Component profile selection

Select every applicable profile for each component. A component may use several. Unlisted profiles are reference material only; if a task introduces a new technology, identify and apply its relevant rules before changing it.

| Component | Profiles | Canonical docs / nested AGENTS.md | Test / deployment target |
| --- | --- | --- | --- |
| TBD | TBD | TBD | TBD |

Available profiles: [Embedded](profiles/EMBEDDED.md), [Docker](profiles/DOCKER.md), [systemd](profiles/SYSTEMD.md), [Hardware/driver](profiles/HARDWARE_DRIVER.md), [Database/storage](profiles/DATABASE.md), [Web/GUI](profiles/WEB_GUI.md), [LLM/agent](profiles/LLM_AGENT.md).

## Approval boundaries

Document exact permitted action, target, limits, duration or milestone, and evidence of owner authorization. An expired or superseded approval is not reusable. Never store credentials here. Unclear or conflicting permissions require owner resolution before the affected mutation.

# Documentation discipline

| Location | Canonical purpose |
| --- | --- |
| README.md | Project introduction, installation/use entry points, links |
| AGENTS.md | Mandatory operating rules, cross-cutting constraints |
| docs/DEVELOPMENT_CONTRACT.md | Approved direction, baseline, non-goals, acceptance |
| docs/PROJECT_RULES.md | Project-specific operational settings and profile selection |
| docs/STATUS.md | Current verified state and blockers |
| TODO.md | Prioritized open tasks only |
| CHANGELOG.md | Relevant user-visible functional changes and fixes |
| docs/architecture/ | Stable components and interfaces |
| docs/decisions/ | Decisions, rationale and durable evidence |
| docs/performance/ | Measured baselines and performance invariants |
| docs/security/ | Security contracts and threat models where needed |
| docs/deployment/ | Verified installation and rollback details |
| docs/work-in-progress/ | Temporary topic handoffs |
| Git history | Historical changes |

Maintain only needed documents. Update affected docs with the implementation, preferably in the same commit; no README noise for irrelevant internal edits. Clearly mark reported historical results, hypotheses, plans and newly verified observations. Do not duplicate raw traces, full code or credentials. Preserve durable findings before deleting stale documents. Use links rather than copies. Keep AGENTS.md within its line budget; replace obsolete facts rather than appending status blocks.

At startup read the core and task-relevant documents, not every file. For large code/docs locate relevant symbols and ranges. Repository structure serves engineering clarity, not arbitrary context fragmentation.

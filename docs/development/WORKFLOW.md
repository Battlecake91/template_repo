# Development workflow

## Classify the task
| Type | Scope |
| --- | --- |
| Investigation / review | Read, trace, measure, report; no runtime mutations |
| Bugfix | Reproduce or trace the cause, minimal correction, regression |
| Feature | Named feature and necessary integration |
| Optimization | Named bottleneck; comparable baseline and after measurements |
| Refactor | Explicitly authorized area only; preserve behavior |
| Experiment | Bounded hypothesis, isolated branch/mock environment, no implicit production integration |
| Deployment | Exact authorized target/revision, preflight, verification, rollback |

Before editing: inspect Git state, actual entry points and callers, applicable contracts, active WIP and subsystem profiles. Identify evidence, protected behavior, acceptance criteria and failure paths. Do not infer implemented behavior from a plan.

Complete coherent work autonomously, including correction and retest. Avoid unnecessary user interactions; stop for consequential scope/safety decisions, operator-only actions or actual blockers. Do not repeatedly retry the same unproven fix. Two unsuccessful correction attempts for an issue trigger a documented root-cause investigation, not a renamed batch.

## Multiple agents
One implementation writer owns integration for a workstream. Delegate expensive trace, research or diagnosis through a narrow read-only task: question, reason, relevant files/symbols, constraints and expected compact result. Experimental branches must be isolated and never merged automatically. Return evidence, affected code, uncertainty, reusable changes and implications, not full transcripts. Coordinate independent parallel work and recheck HEAD before writing.

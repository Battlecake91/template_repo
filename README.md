# Agent development template

A reusable, documentation-first contract for coding agents, derived from operational lessons in Streaming, LeCroy, Codex NAS and ZFS Backup, with additional firmware, GUI, data and LLM rules.

## Adopt in a project

1. Copy the template into a new repository, or review and selectively integrate it into an existing repository. Never overwrite existing project-specific constraints or user work.
2. Fill in [PROJECT_RULES.md](docs/PROJECT_RULES.md) and [DEVELOPMENT_CONTRACT.md](docs/DEVELOPMENT_CONTRACT.md) with the owner. Establish the baseline, strategy, non-goals, test environments and approval gates before implementation. Unknown values stay unknown.
3. Select profiles per component; combinations are normal. Keep unused profiles available as references, not mandatory startup reading.
4. Record the current verified state in [STATUS.md](docs/STATUS.md) and open work in [TODO.md](TODO.md). Create topic WIP files only for substantial unfinished work.
5. Keep root [AGENTS.md](AGENTS.md) small. Put stable technical details in canonical architecture/decision documents and stricter subsystem rules in nested AGENTS.md when useful.

## Reading map

| Activity | Required material |
| --- | --- |
| Start / resume work | AGENTS.md, project rules, contract, relevant WIP and subsystem rules |
| Implement / investigate | docs/development/WORKFLOW.md and applicable profiles |
| Test | docs/development/TESTING.md and applicable profiles |
| Git / release | docs/development/GIT.md |
| Documentation / handoff | docs/development/DOCUMENTATION.md, HANDOFF.md |
| Deployment / sensitive operations | docs/development/DEPLOYMENT.md, SECURITY.md and applicable profiles |

Profiles: [Embedded](docs/profiles/EMBEDDED.md), [Docker](docs/profiles/DOCKER.md), [systemd](docs/profiles/SYSTEMD.md), [Hardware/driver](docs/profiles/HARDWARE_DRIVER.md), [Database/storage](docs/profiles/DATABASE.md), [Web/GUI](docs/profiles/WEB_GUI.md), [LLM/agent](docs/profiles/LLM_AGENT.md).

The template is guidance and a review contract, not a sandbox or security boundary. CI checks documentation consistency, not agent compliance or deployment safety. Actual permissions, branch protection, tests and external approval enforcement must be configured separately. No production operation is authorized by copying this template.

## Provenance

The rule set generalizes lessons from the owner's projects: [streaming](https://github.com/Battlecake91/jelly-yt-mediamtx-streamer), [LeCroy](https://github.com/Battlecake91/lecroy_wr6k_64bit_driver), [Codex NAS](https://github.com/Battlecake91/codex-cli-nas), [ZFS Backup](https://github.com/Battlecake91/zfs_backup_cockpit), and supplemental projects. No project-specific secrets, deployment addresses or experimental hardware procedures are included.

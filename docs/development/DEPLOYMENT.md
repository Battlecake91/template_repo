# Deployment and operator commands

Read project settings and applicable profiles. Verify exact host, live revision, running entry point, effective configuration, service identity, data paths and permissions. Do not assume Git checkout equals deployment. Do not invent paths, credentials, API routes or service names.

Preflight expected state and authorized immutable target where practical. Back up files/data to be changed with ownership/permissions and compatibility requirements. Stage/validate, apply the smallest necessary change, restart only affected services if required, poll actual readiness with a deadline, verify intended functionality and inspect bounded redacted logs. Documentation-only changes need no restart.

Prefer incremental, repeatable updates, atomic writes and git pull --ff-only when appropriate. Keep persistent data separate from code. Rollback must restore replaced artifacts/configuration without destroying new user data; preserve diagnostic evidence and stop on unexpected state. Do not automatically replay uncertain mutations.

Give copy-ready commands grouped by actual host; include preflight, error handling, checks and rollback when relevant. Avoid shell-wide set -e, pipefail, || exit, logout or other shell-terminating constructs in interactive SSH blocks; use explicit conditional checks or isolated subprocesses. No blind global cleanup. Do not claim deployment success before actual evidence. Never execute an unauthorized live operation.

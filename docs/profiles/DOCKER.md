# Docker / container profile

Verify actual Compose project, service, image/revision, entrypoint, env source, mounts, networks, user and health contract. Preserve volumes, bind mounts, credentials, networks, permissions and resource limits. Never use volume removal or broad prune as a routine fix.

Build/recreate only affected services; no unapproved new stacks or host changes. Use the approved test topology (isolated by default; existing service only with explicit authorization). Preserve rollback image/config and persistent-data compatibility. Prefer pinned dependencies where needed for reproducibility.

Container running, healthcheck, API readiness and completed application action are separate checks. Poll bounded readiness and verify content/state, not fixed delays. Inspect bounded redacted logs and comparable resource measurements. Verify actual image/revision after deployment. No unauthorized Docker socket access, privilege expansion or host mounts.

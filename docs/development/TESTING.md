# Testing and acceptance

Define measurable acceptance criteria and evidence levels before changes. Match the accepted reference and relevant environment. Run focused tests before wider regression. Exercise error/abort/recovery, concurrency, security, and compatibility where relevant. Never weaken requirements to pass tests.

- Verify actual interpreter/compiler, dependencies, test fixtures and revision. Missing test tools are BLOCKED; tests not run are NOT TESTED.
- Prefer reproducible scripts, synthetic fixtures, mocks and isolated environments; use live systems only within project-approved limits. Keep valuable regression tests, remove obsolete or redundant temporary diagnostics.
- Distinguish static checks, build, unit, integration, CI, deployment, live function and owner acceptance. None implies another. Security gates remain independent.
- For performance/timing, compare the same operating conditions, workload and instrumentation; record units, sample sizes and uncertainty.
- For asynchronous systems poll actual readiness and operation completion separately with bounded request timeouts, deadline and diagnostic output. A process, open port or HTTP 200 alone is insufficient. Fixed sleeps are acceptable for intentional observation, not readiness.
- On failure collect bounded, redacted diagnostic evidence before reboot/recreate/rollback where safe. Do not continue hazardous operations or blindly repeat mutations.
- Report revision, commands, environment, result (PASS/FAIL/BLOCKED/NOT TESTED), relevant evidence and limitations. Historical reported results are not fresh tests.

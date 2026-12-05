# Native system service profile

Verify actual unit and overrides, ExecStart, running process/revision, service user/group, working directory, environment file paths, sandboxing, ports and data locations. Distinguish development checkout from production installation; preserve existing local configuration, data, permissions and credentials.

No unapproved changes to units, packages, firewall, nginx, network or host settings. Stage changes, validate syntax and permissions, use the smallest restart/reload, and only daemon-reload when necessary. Back up replaced files and effective unit configuration.

Check systemd state plus actual service readiness, functional responses and bounded journal diagnostics; a running process alone is not acceptance. Preserve existing timers, watchdogs and recovery behavior. Do not restart unrelated services. Include an exact restoration path.

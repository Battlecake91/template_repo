# Embedded / firmware profile

Verify target board, MCU, toolchain, build flags, memory map, hardware revision and actual firmware entry point. Preserve pin assignments, clocks, timing, interrupts, DMA, watchdogs, protocol and electrical limits. Check RAM/flash/stack and timing budgets where affected; avoid unnecessary dynamic allocation and blocking in time-critical paths.

Protect startup, reset, brownout, abort and fail-safe behavior. Do not disable protections or change thresholds as collateral work. Review shared state, concurrency and hardware ownership. Validate both ends of changed protocols, units and compatibility.

Build the affected environment; run host tests/mocks and appropriate hardware tests separately. No unapproved flashing, OTA, actuator motion or power switching. Confirm actual flashed revision and real behavior before hardware PASS. Use safe fixtures and known stimuli. Retain recovery image and verified recovery route. Follow explicit generated firmware/release artifact policy.

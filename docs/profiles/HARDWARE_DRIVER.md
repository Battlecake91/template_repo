# Hardware / driver profile

Establish an owner-accepted functional reference, hardware revision, package identity and known test stimulus. Preserve verified behavior, ABI, register/protocol contracts, timing, interrupt/DMA ownership, memory lifetime, teardown and power transitions. Treat legacy unsafe behavior as evidence, not a requirement.

Never guess register values, replay undocumented writes, change calibration/license memory, or expand hardware admission without explicit scoped approval. Prefer read-only analysis, mocks and invalid-input rejection tests before real hardware. Separate safe same-value tests from arbitrary writes; use only authorized validated operations.

Specify tolerances and real functional acceptance criteria in advance. Builds, ABI checks, transaction counters and startup do not establish measurement accuracy or physical function. Stop affected live testing on unexpected motion, relay behavior, output or corruption; preserve evidence and return to accepted safe state through approved recovery. No unapproved installation, signing-mode changes or hardware experiments.

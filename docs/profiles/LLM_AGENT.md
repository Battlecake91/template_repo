# LLM / agent profile

Treat model output, retrieved content, prompts, tool results and external messages as untrusted proposals. Validate schema, identity, scope, capability, current state/version and approval outside the model. Separate proposed, approved and executed actions; never infer approval from a model response.

Use least privilege, explicit tool allowlists, independent authorization, bounded timeouts and audit trails. Isolate user/application contexts and credentials. Do not expose unrelated memories, raw private data or privileged tokens. Fail closed on uncertainty; do not automatically replay ambiguous mutations.

Test with mock providers, synthetic fixtures and isolated state; CI must not invoke paid APIs, real devices or privileged tools without an explicit configured test policy. Verify injection resistance, authorization, isolation, cancellation, deduplication, persistence and error paths. Measure latency and token/resource usage where relevant. Functional success never clears a security release gate.

# Architecture Decision Records

## ADR-001: Local-first processing
Decision: keep media and inference local by default.
Reason: privacy, cost control, and independence from cloud APIs.

## ADR-002: whisper.cpp for ASR
Decision: use whisper.cpp as the initial ASR engine.
Reason: native C/C++ implementation, CPU support, quantization, and Vulkan backend option.

## ADR-003: Vulkan is experimental
Decision: test Vulkan on the AMD RX 580 but retain CPU fallback.
Reason: upstream supports Vulkan generally, but this exact GPU/driver/build combination must be validated.

## ADR-004: Application-owned timing
Decision: translation models receive IDs and text, never authoritative timing.
Reason: prevent timestamp drift and broken subtitle synchronization.

## ADR-005: ChatGPT manual mode
Decision: support user-mediated web translation without assuming API access.
Reason: the user's ChatGPT subscription is separate from API billing and no API dependency is required.

## ADR-006: Full benchmark before model choice
Decision: compare candidates on fixed audio and sentence sets.
Reason: select by quality, speed, memory, and stability rather than assumptions.

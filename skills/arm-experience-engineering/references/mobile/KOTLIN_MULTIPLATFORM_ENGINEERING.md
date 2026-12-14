# Kotlin Multiplatform and Compose Multiplatform

Make the reuse boundary explicit: (1) shared business/domain logic; (2) shared data layer; (3) shared design tokens; (4) shared UI via Compose Multiplatform; or (5) fully native UI with shared logic. Shared code does not require shared interface.

Document module ownership, platform source sets, native UI strategy, shared tokens, platform-specific motion/graphics, Swift/Android interoperability, lifecycle and fallback behavior. Use native APIs where fidelity, accessibility, hardware or performance calls for them. Validate Compose and KMP support matrices for target OS/version. Do not force iOS and Android interfaces to be identical when native conventions improve usability.

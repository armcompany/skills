# Graphics and cinematic experience engineering

Use 3D, shaders, particles, lighting, depth and custom rendering only when they support the product story or task. Establish capability tiers, adaptive quality, memory budgets, context loss and fallback behavior. On Web use WebGL/WebGPU/Three.js; on mobile choose platform-native or cross-platform renderers after profiling. Track GPU time, frame pacing, asset transfer/decode, memory, thermal/battery impact and lifecycle cleanup.

Scrollytelling must preserve user control, semantic document order, keyboard access and reduced-motion mode. Cinematic motion may guide attention but must not obscure controls or delay essential actions. Validate on representative low/high capability devices.

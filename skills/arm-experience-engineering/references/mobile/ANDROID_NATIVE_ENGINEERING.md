# Android Native Engineering

Use Kotlin, Compose or Views according to existing architecture; Compose Animation, MotionLayout, Canvas/Android Graphics, RenderEffect/RuntimeShader/AGSL, Vulkan/OpenGL ES, Filament, haptics and coroutines as needed. Verify API level, device GPU support and library lifecycle.

Patterns include shared transitions, visibility/content, gestures/navigation, springs, scroll motion, shaders/3D, custom canvas, sheets/lists, physics, charts and Material transitions. Respect native/Material patterns, accessibility settings, font scale, system animator scale and density. Avoid main-thread blocking and excess recomposition; test low-end devices and minimum Android version.

Use Compose UI Tests/Espresso, Macrobenchmark, Profiler, Android Lint and screenshot tests where configured.

For frequently changing Compose animation values, defer state reads with lambda modifiers or use draw-phase graphics transforms where suitable; profile the actual screen. The [Compose animation guide](https://developer.android.com/develop/ui/compose/animation/quick-guide) and [Compose performance guide](https://developer.android.com/develop/ui/compose/performance) describe phase costs and measurement practices.

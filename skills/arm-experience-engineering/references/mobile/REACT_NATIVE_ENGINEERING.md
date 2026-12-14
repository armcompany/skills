# React Native Engineering

Prefer React Native CLI when ARM needs direct native project control and custom native integration. Expo is supported when its managed/prebuild workflow, SDK and native modules fit the product. Preserve an existing stack. Validate every library against the project's React Native, architecture and OS minimum versions.

Stack options: React Native, TypeScript, Reanimated, Gesture Handler, Skia, React Navigation, Expo Router, Lottie, Rive, Hermes, Fabric, TurboModules, JSI, native modules/components and platform APIs. Choose only what the experience needs.

Engineer onboarding, shared-element-like transitions, gesture interfaces, interactive sheets, navigation, parallax/collapsing headers, scroll motion, cards/swipes, custom refresh, tab bars, splash/showcase, charts, physics, skeletons, haptics, drawing/canvas, shaders and animated type with accessible fallbacks. Validate platform constraints; shared-element APIs vary by library/version.

Keep frame-critical work on UI thread/worklets where suitable. Avoid JS-thread-dependent complex animation, unnecessary renders and blocking interaction. Respect app lifecycle, release graphics resources, profile memory/battery, and validate on physical devices when available. Do not call simulator-only evidence device validation.

Gates: Jest/RNTL for component behavior; Maestro/Detox for app flows when configured; Android emulator/iOS simulator screenshots and profiling per target. Report unavailable tool as not run/fail when required.

## Version and toolchain checks

React Native's official documentation states that the New Architecture is enabled by default in new projects since 0.76; verify the target app/library compatibility rather than treating architecture availability as proof of a speedup. Expo development builds allow native libraries and native configuration, so evaluate them when Expo Go's native module limits matter.

Official references: [React Native New Architecture](https://reactnative.dev/architecture/landing-page), [Expo development builds](https://docs.expo.dev/develop/development-builds/introduction/).

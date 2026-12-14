# Platform benchmark notes

Reviewed 2026-12-14 against official platform documentation:

- React Native New Architecture and JSI/Fabric/TurboModules provide native interop and renderer capabilities, but enabling them does not guarantee an app-level performance improvement. Evaluate the actual bottleneck and library compatibility. [React Native](https://reactnative.dev/architecture/landing-page)
- Expo development builds support native libraries/configuration and are an option when Expo Go's fixed native runtime is insufficient. This keeps Expo viable for projects needing native modules; CLI remains a valid choice for greater native project control. [Expo](https://docs.expo.dev/develop/development-builds/introduction/)
- SwiftUI provides a Reduce Motion system preference; adapt depth and large motion while retaining useful state communication. [Apple](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion)
- Compose animation performance depends on work in composition/layout/draw; defer rapidly changing state reads and profile rather than assuming an animation API is cheap. [Android Developers](https://developer.android.com/develop/ui/compose/animation/quick-guide)

These findings inform the references; they are not a universal technology ranking. Recheck official documentation and library compatibility against each project's pinned SDK/runtime at implementation time.

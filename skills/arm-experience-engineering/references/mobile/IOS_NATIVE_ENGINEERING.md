# iOS Native Engineering

Use Swift, SwiftUI, UIKit, Core Animation/Graphics, Metal/MetalKit, RealityKit, SpriteKit, Core Haptics and Swift Concurrency; SceneKit only where appropriate for legacy needs. Verify API availability and lifecycle against deployment target and current SDK documentation.

Support matched geometry, interactive/hero/custom transitions, springs, gestures, 3D, shaders/Metal, dynamic materials, haptics, scroll effects, tab bars, drawing and physics when justified. Respect Apple HIG, Dynamic Type, Reduce Motion, VoiceOver, safe areas, orientation and device sizes. Avoid Main Thread blocking and retain cycles. Validate minimum iOS version.

Use XCTest/XCUITest, Instruments, Xcode performance tools, Accessibility Inspector and screenshot tests when available. A simulator run is not physical-device evidence.

SwiftUI exposes the system Reduce Motion preference; large and depth-simulating motion should respond to it. See [SwiftUI `accessibilityReduceMotion`](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion) and [Apple accessibility guidance](https://developer.apple.com/design/human-interface-guidelines/accessibility/).

# Universal motion intent tokens

Source intent (milliseconds; runtime adapters map semantics, not numeric equivalence):

```json
{"motion":{"duration":{"instant":0,"fast":120,"normal":240,"slow":400,"cinematic":800},"spring":{"responsive":{"stiffness":300,"damping":30}},"easing":{"standard":"standard","emphasized":"emphasized"}}}
```

Adapters are supplied as examples in `core/motion-system/adapters/`. Spring parameters and easing curves differ among CSS, RN/Reanimated, SwiftUI/Core Animation, Compose/Kotlin, Flutter and Compose Multiplatform. Preserve perceived intent and validate visually on target platforms; do not imply mathematical equivalence. Honor reduced-motion settings and allow platform-native motion conventions.

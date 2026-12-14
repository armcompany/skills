abstract final class ARMDesignTokens {
  static const spacing = <int, double>{1:4, 2:8, 3:12, 4:16, 6:24, 8:32};
  static const radius = <String, double>{'small':4, 'medium':10, 'large':20};
  static const motion = <String, Duration>{'fast':Duration(milliseconds:120), 'normal':Duration(milliseconds:240), 'slow':Duration(milliseconds:400), 'cinematic':Duration(milliseconds:800)};
}

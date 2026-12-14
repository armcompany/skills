# Platform Discovery Gate

Complete before interface changes. Mark each value known/inferred/unknown and resolve required unknowns. Do not infer platform from language alone.

```yaml
experience:
  platform: mobile
  targets: [ios, android]
  product_type: application
  audience: "<audience>"
  implementation:
    strategy: cross-platform
    framework: react-native
    stack_existing: true
  architecture:
    existing_project: true
    preserve_existing_patterns: true
    summary: "<architecture>"
  operating_systems: [ios, android]
  devices: [phone, tablet]
  native_capabilities: [haptics]
  graphics:
    three_dimensional: true
    adaptive_quality: true
  motion:
    enabled: true
    complexity: advanced
  requirements:
    performance: "<budget and device class>"
    accessibility: "<standard and accommodations>"
    offline: false
    distribution: "<store/web/enterprise>"
    security: "<constraints>"
    hardware: [haptics]
  design_system:
    existing: true
    source: "<tokens/components>"
  governance:
    skill_required: true
    enforcement: strict
```

Required discovery fields also include product type, audience, existing stack and architecture, OS, devices, native APIs, 3D need, animation complexity, performance, accessibility, offline, distribution, security, hardware integration, design system and governing constraints. Resolve uncertainty with the user or project evidence before implementing. Material architectural choices require an ADR. For backend-only work, this gate is not applicable.

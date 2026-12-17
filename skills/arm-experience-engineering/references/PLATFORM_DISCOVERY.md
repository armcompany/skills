# Platform Discovery Gate

Use focused discovery before starting a product or platform, making a material experience change, or when context is missing or contradictory. For routine changes, reuse the existing profile and resolve only unknowns that affect the task. The formal profile and CLI gate below are for projects adopting AECF; other projects do not need to create `.arm/experience.yaml` just to use this skill. Select what the product needs; do not assume that every site needs multiple folds, every app needs multiple screens, or every interface needs animation or advanced graphics.

## Product and experience profile

Choose one product type: website, web application, PWA, mobile application, desktop application, cross-platform application, or other.

Choose an archetype and one or more characteristics from the schema. Then choose exactly one composition and capability level for each axis:

| Axis | Choices |
|---|---|
| Composition | no-folds, one-fold, multiple-folds, one-screen, multiple-screens, mixed |
| Motion | none, minimal, functional, expressive, cinematic |
| Rendering | static, 2d, 3d |
| Shader effects | none, 2d, 3d |

no-folds is valid for a simple site or single view. none means no interface animation; it is a first-class profile. static means no custom 2D/3D/shader rendering. These choices constrain implementation scope and do not remove ordinary platform accessibility behavior.

When adopting AECF, save the completed profile as `.arm/experience.yaml`. A starting example is installed as `.arm/experience/EXPERIENCE.template.yaml`. Use `arm-experience check-discovery` to validate its schema and consistency.

## Complete platform discovery

```yaml
experience:
  platform: web
  targets: [desktop-browser, mobile-browser]
  product_type: website
  audience: "Public visitors seeking company information"
  experience_profile:
    archetype: informational
    characteristics: [content, navigation]
    composition: no-folds
    motion: none
    rendering: static
    shader_effects: none
    selection_basis: discovery
    rationale: "Single content view; no scroll narrative, custom animation, or rendered graphics required."
  implementation:
    strategy: existing-stack
    framework: "<framework>"
    stack_existing: true
  architecture:
    existing_project: true
    preserve_existing_patterns: true
    summary: "<architecture>"
  operating_systems: [macos, windows, ios, android]
  devices: [phone, tablet, desktop]
  native_capabilities: []
  graphics:
    three_dimensional: false
    shaders: false
    adaptive_quality: false
  motion:
    enabled: false
    complexity: none
  requirements:
    performance: "<budget and device class>"
    accessibility: "<standard and accommodations>"
    offline: false
    distribution: "<web/store/enterprise>"
    security: "<constraints>"
    hardware: []
  design_system:
    existing: true
    source: "<tokens/components>"
  governance:
    skill_required: true
    enforcement: strict
```

For a formal AECF profile, identify OS, device classes, native/hardware APIs, 3D/shader needs, animation complexity, performance budgets, accessibility requirements, offline behavior, distribution, security restrictions and existing design system. Run `check-discovery` for the updated profile before implementation. In other projects, resolve only material unknowns before making decisions that depend on them. Existing projects keep their stack and architecture; migration needs explicit authorization. Backend-only changes do not require experience discovery.

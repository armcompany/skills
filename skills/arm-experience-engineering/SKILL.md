---
name: arm-experience-engineering
description: Design, build, and review user-facing web or mobile experiences, including interaction, motion, accessibility, and performance. Use for UI, UX, navigation, design-system, animation, or visual-asset work; use the governance workflow only when adopting or operating AECF controls.
metadata:
  organization: ARM Develop
  version: 2.1.0
  category: Design Engineering, Creative Engineering, Web & Mobile Architecture
  primary-agent: OpenAI Codex
  compatibility: Agent Skills
---

# ARM Experience Design & Engineering

Use this skill for user-facing interface work. Scale discovery, specifications, and validation to the change. The ARM Experience Compliance Framework (AECF) is an optional project-adoption workflow; instructions alone do not prove a check ran or block a merge.

## Interface workflow

1. Classify the change. For backend-only or documentation-only work, record `NOT_APPLICABLE` only when the classifier and reason support it; uncertain impact needs review.
2. Reuse the project's platform profile, architecture, and design system when available. For a new product/platform, a material experience change, or missing or contradictory context, do focused discovery and resolve only unknowns that affect the work. Create or update the formal [Platform Discovery Gate](references/PLATFORM_DISCOVERY.md) profile only when the project adopts AECF; do not make a small UI edit produce a full product inventory.
3. Read only relevant guidance: [art direction](core/art-direction/ART_DIRECTION.md), [design tokens](core/design-system/TOKENS.md), [motion intent](core/motion-system/MOTION_TOKENS.md), and the applicable [Web](references/web/WEB_ENGINEERING.md), [React Native](references/mobile/REACT_NATIVE_ENGINEERING.md), [iOS](references/mobile/IOS_NATIVE_ENGINEERING.md), [Android](references/mobile/ANDROID_NATIVE_ENGINEERING.md), [Flutter](references/mobile/FLUTTER_ENGINEERING.md), or [Kotlin Multiplatform](references/mobile/KOTLIN_MULTIPLATFORM_ENGINEERING.md) reference. Desktop details are in [its adapter guide](references/desktop/DESKTOP_ENGINEERING.md).
4. Specify in proportion to scope. For a new journey or substantial screen/fold, use the [screen contract](references/SCREEN_ENGINEERING.md). For a small change, state affected behavior and acceptance criteria. Catalogs are optional patterns; write an ADR only for a material technology or architecture decision.
5. Implement within the existing stack and patterns. Use the [technology decision matrix](references/TECHNOLOGY_DECISIONS.md) when choosing or changing an animation/rendering approach. For web motion, read [GSAP engineering](references/web/GSAP_ENGINEERING.md) when GSAP or ScrollTrigger is relevant; do not add a motion library just to animate a simple state change.
6. Validate with the project's available checks and inspect the changed experience at relevant viewports. Run `arm-experience validate` and require commit-bound evidence only when the project has adopted AECF. Never report an unavailable runtime or missing tool as validated; state what was and was not checked.

## AECF adoption and operation

Use this workflow only when asked to introduce, configure, audit, or operate AECF controls. Read [governance](references/GOVERNANCE.md), [CLI](references/CLI.md), and [integration](references/INTEGRATION.md) as relevant. CI, protected-branch settings, signed attestations, and platform runtimes need project-specific setup; templates do not configure them automatically. A waiver must be scoped, approved by someone other than its requester, and unexpired.

## Reference routing

Load only references relevant to the current platform and task. See [experience catalogs](references/EXPERIENCE_CATALOGS.md) for optional patterns, [CLI](references/CLI.md) for command behavior, [governance](references/GOVERNANCE.md) for evidence and waiver limits, and [integration](references/INTEGRATION.md) for CI and hooks. Platform guidance requires the relevant runtime and project tools to be validated.

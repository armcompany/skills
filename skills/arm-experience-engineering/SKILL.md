---
name: arm-experience-engineering
description: Govern and engineer high-quality web and mobile experiences, including immersive motion, graphics, accessibility, performance, and compliance. Use when creating or changing UI, UX, navigation, design systems, animation, graphics, or visual assets; not for backend-only changes.
metadata:
  organization: ARM Develop
  version: 2.0.0
  category: Design Engineering, Creative Engineering, Web & Mobile Architecture
  primary-agent: OpenAI Codex
  compatibility: Agent Skills
---

# ARM Develop Experience Design & Engineering

Apply this skill to interface changes in websites and applications. It is both a design engineering workflow and a governance component; instructions alone do not attest to agent comprehension. The enforceable claim is that required workflows ran and their evidence passed.

## Required workflow

1. Classify the requested change. Backend-only and documentation-only work is `NOT_APPLICABLE` when the classifier and a reason support that result; uncertain impact routes to mandatory review.
2. Complete the [Platform Discovery Gate](references/PLATFORM_DISCOVERY.md) before interface implementation. Select product type, experience archetype, composition, motion and graphics. A static single-view site with no folds, no animation and static graphics is a valid profile. Load fold/scrollytelling patterns only when the selected composition requires them.
3. Preserve an existing project's stack and patterns. Do not migrate technology without explicit authorization. Record material technology decisions as ADRs using [ADR template](templates/adr.md).
4. Read the [art direction](core/art-direction/ART_DIRECTION.md), canonical [design tokens](core/design-system/TOKENS.md) and motion intent when these concerns apply. Read only the applicable platform reference: [Web](references/web/WEB_ENGINEERING.md), [React Native](references/mobile/REACT_NATIVE_ENGINEERING.md), [iOS](references/mobile/IOS_NATIVE_ENGINEERING.md), [Android](references/mobile/ANDROID_NATIVE_ENGINEERING.md), [Flutter](references/mobile/FLUTTER_ENGINEERING.md), or [Kotlin Multiplatform](references/mobile/KOTLIN_MULTIPLATFORM_ENGINEERING.md). Desktop can extend these contracts through [its adapter guide](references/desktop/DESKTOP_ENGINEERING.md) without blocking Web/Mobile.
5. Write a screen/fold specification using [screen contract](references/SCREEN_ENGINEERING.md) and existing design-system tokens. Use [catalogs](references/EXPERIENCE_CATALOGS.md) when they fit; they are patterns, not mandatory features.
6. Implement the experience. Preserve cinematic folds, scrollytelling, motion, 3D, shader, art direction, responsive behavior, performance and accessibility requirements described in applicable references. Select technology by the [decision matrix](references/TECHNOLOGY_DECISIONS.md), never popularity alone.
7. Run `arm-experience validate` or the equivalent project CI workflow. Never label an unavailable platform runtime as validated. Missing, stale, unbound, manually asserted, or unverifiable required evidence fails closed.
8. Bind reports to the analyzed commit and file hashes. Record deviations as scoped, approved, unexpired waivers; an agent cannot approve its own waiver.

## Governance layers

Use the [AECF governance model](references/GOVERNANCE.md): L0 steering and L1/L2 agent instructions guide behavior; L3 specifications and L4 executable policy validate it; L5 hooks catch local mistakes but are bypassable; L6 tests and L7 CI run authoritative checks; L8 protected branches enforce merge requirements; L9 evidence records results; L10 human reviewers govern exceptions and protected controls. Do not claim AGENTS.md or this skill alone can block a merge.

## Progressive disclosure

Load only task-relevant platform references. For detailed CLI behavior see [CLI](references/CLI.md); for policy, evidence, waiver semantics, and limitations see [AECF](references/GOVERNANCE.md); for CI and hooks see [integration](references/INTEGRATION.md). Platform-specific validation requires the corresponding tools and runtime.

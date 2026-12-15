# ARM Experience Engineering — project adoption template

For any task that may change user-visible experience:

1. Classify impact; when uncertain, require review.
2. Load `arm-experience-engineering` (minimum version 2.0.0). Stop visual implementation if unavailable.
3. Identify target platform and complete the Platform Discovery Gate before UI changes. Choose product type, characteristics, fold/screen composition, motion level and graphics level; do not assume folds or animation.
4. Read applicable platform and accessibility/performance references only.
5. Respect the existing architecture, design system, and tokens. Do not migrate stack without authorization.
6. Produce screen/fold specifications, acceptance criteria, and ADRs for material architecture choices.
7. Implement against the specification.
8. Run required policy, engineering, visual, accessibility, and performance gates.
9. Generate commit-bound, tool-produced evidence and the compliance manifest.
10. Correct failures. Do not claim completion while required checks are missing, failed, stale, or unavailable.

`AGENTS.md` is agent guidance, not a security boundary. Enforce the policy in CI and protected branch settings controlled by repository administrators. Backend-only/documentation-only changes should not run visual gates when the classifier verifies no UI impact.

# ARM Experience Engineering — project adoption template

For user-facing experience work, scale the process to the change. Reuse established project context for routine edits. Apply the full adoption steps below when a task introduces or materially changes the project experience profile or AECF governance.

1. Classify impact; when uncertain, require review.
2. Load `arm-experience-engineering` (minimum version 2.1.0). Stop visual implementation if unavailable.
3. For a new product/platform or material experience change, identify target platform and resolve context that affects the work. Complete the formal Platform Discovery Gate when adopting or updating AECF; for routine changes, reuse the existing profile. Do not assume folds or animation.
4. Read applicable platform and accessibility/performance references only.
5. Respect the existing architecture, design system, and tokens. Do not migrate stack without authorization.
6. Use a screen/fold specification for a new journey or substantial experience; for smaller changes, record affected behavior and acceptance criteria. Write ADRs for material architecture choices.
7. Implement against the specification.
8. Run project checks appropriate to the change. Run policy gates and generate commit-bound evidence only when AECF is adopted and the relevant checks are configured.
9. Correct failures. Do not claim completion while required checks are missing, failed, stale, or unavailable.

`AGENTS.md` is agent guidance, not a security boundary. Enforce the policy in CI and protected branch settings controlled by repository administrators. Backend-only/documentation-only changes should not run visual gates when the classifier verifies no UI impact.

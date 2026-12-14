# ARM Experience Compliance Framework (AECF)

AECF applies to new sites/apps/screens/folds/components, redesigns, design-system, motion, navigation, interaction, 3D, shader and experience-affecting asset changes. Backend-only and documentation-only changes bypass visual gates only when classification evidence supports that conclusion. Ambiguity requires review.

## Layer model

| Layer | Mechanism | Effect |
|---|---|---|
| L0 | Steering / engineering direction | Guides |
| L1 | AGENTS.md | Instructs agent to select skill |
| L2 | Skill workflow | Instructs and routes references |
| L3 | Specifications, schemas, acceptance criteria | Machine-verifiable gates |
| L4 | Policy as Code | Executable gate |
| L5 | Git hooks | Local block; bypassable |
| L6 | Automated tests | Engineering, visual, accessibility, performance validation |
| L7 | CI/CD | Required automated checks |
| L8 | Branch protection / rulesets | Blocks merge when enforced by repo host |
| L9 | Compliance evidence | Commit-bound traceability and validation |
| L10 | Human governance | Authorized review, policy administration and exceptions |

Flow: Developer/agent → AGENTS.md → skill → specification-driven work → platform discovery → Web/Mobile implementation → policy → hooks → CI quality gates → evidence → protected branch → release. The decisive enforcement is outside the agent: CI and branch rules administered by authorized repository owners. Templates cannot configure remote protection without permissions.

## States and fail-closed rules

Results are `PASS`, `FAIL`, `NOT_APPLICABLE`, `WAIVED`. Missing/stale evidence, tool errors, failed infrastructure and invalid policy are failures when the gate applies. `NOT_APPLICABLE` requires classifier result and verifiable reason. `WAIVED` requires a specific authorized, unexpired record, with requester distinct from approver. No self-approval.

## Evidence model

The CLI verifies skill id/version and distribution hash, policy version, platform/change, commit, analyzed file hashes, tool identifiers and exit status, timestamps and evidence report digests. Screenshots and report files must exist and match declared hashes; evidence must identify the commit and analyzed files. Manually entered gate fields alone never pass. CI adapters should create artifacts after tools run and emit signed attestations using the provider's trusted identity. This implementation does not establish a signing trust root or prove an agent read/understood instructions.

## Bypass resistance

Protect `AGENTS.md`, `.arm/`, workflow files, `scripts/compliance/`, and `CODEOWNERS` through CODEOWNERS plus required independent review. Require all `arm/*` checks in branch rules, disallow bypass/admin exceptions where supported, and restrict policy/workflow/environment administration to authorized maintainers. Pin dependencies and verify policy/skill hashes. Local hooks are convenience only. Policies and workflows must be protected outside the agent's authority; repository settings are not managed by this package.

## Waivers

Use `templates/waiver.yaml`. Waivers identify ticket, gate, justification, scope, authorized approver and expiry. The validator rejects expired, unscoped, unapproved, or self-approved waivers. Waiver storage/audit retention and reviewer identity trust are repository-specific.

## Limits

Policy checks can verify artifacts and tool-produced reports, not visual taste or agent comprehension. Visual and platform claims depend on real browser/device/simulator runs. CI templates are starting points; no remote branch protection is assumed. Use independent human review and trusted CI attestations for high-assurance governance.

## Required CI check names

Configure these host-side required checks: `arm/experience-policy`, `arm/skill-compliance`, `arm/design-system`, `arm/visual-validation`, `arm/accessibility`, `arm/performance`, `arm/engineering`, `arm/security`. See `enforcement/policies/required-checks.yaml`.

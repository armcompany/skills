# Install and integrate

## Adopt in a project

Run `arm-experience init --project PATH` to install `.arm/experience-policy.yaml`, schema, CLI and an AGENTS.md section template. Review the merge before adopting. Existing AGENTS.md is not overwritten. Add generated instructions manually.

## Local hooks

Copy `enforcement/git-hooks/pre-commit` and `pre-push` into `.git/hooks` or adapt for Husky/Lefthook. Hooks are optional and bypassable (`--no-verify`); do not use them as the compliance boundary.

## CI

Templates are in `enforcement/ci/`. Configure the repository's actual build, tests and tool runners. Required check names: `arm/experience-policy`, `arm/skill-compliance`, `arm/design-system`, `arm/visual-validation`, `arm/accessibility`, `arm/performance`, `arm/engineering`, `arm/security`. Branch protection must require all checks, reject stale approvals as appropriate, and protect governance files with CODEOWNERS. An administrator must configure host settings; the package cannot assume permissions.

Do not mark visual/accessibility/performance checks successful unless the configured tool ran on the target platform and emitted current evidence bound to the commit. Missing runtime is failure if policy requires that gate.

After init, copy .arm/experience/EXPERIENCE.template.yaml to .arm/experience.yaml, select product characteristics, and run arm-experience check-discovery before interface work.

# ARM Develop Experience Design & Engineering Skill

Version 2.0.0. Agent Skill and AECF governance starter for ARM's Web and Mobile projects.

## Quick start

```sh
python3 cli/arm_experience.py init --project /path/to/project
cd /path/to/project
cp .arm/experience/EXPERIENCE.template.yaml .arm/experience.yaml
# Edit the product/profile choices, then run:
python3 .arm/experience/cli/arm_experience.py check-discovery
python3 .arm/experience/cli/arm_experience.py doctor
python3 .arm/experience/cli/arm_experience.py validate --platform web --base origin/main --head HEAD
```

`init` copies the policy, schema, CLI, and project guidance. Python 3.10+ and PyYAML are needed for YAML policy parsing. The CLI validates the delivered policy and manifest against the included JSON Schemas using the schema keywords present in those files. External build, visual, accessibility and device checks must be configured by the project; absent required tools fail closed. `init` pins the copied skill distribution hash into the generated policy; do not edit governance artifacts without independent review.

Build the reproducible source bundle by running python3 scripts/package_skill.py; output is dist/arm-experience-engineering-2.0.0.zip. See [installation and integration](references/INTEGRATION.md), [governance limits](references/GOVERNANCE.md), and [implementation status](IMPLEMENTATION_STATUS.md). GitHub Actions, GitLab, Azure DevOps, Jenkins and Harness examples are templates; repository administrators must configure required checks and protected branches.

# `arm-experience` CLI

Python 3.10+, PyYAML, git. Invoke as `python3 cli/arm_experience.py` in source, or install as `arm-experience` using the optional `pyproject.toml` entry point.

Commands: `init`, `doctor`, `classify`, `check-discovery`, `validate`, `audit`, `evidence`, `compliance`, `report`, `check-policy`, `check-design-system`, `check-performance`, `check-accessibility`, and `check-visual`.

`check-discovery --spec .arm/experience.yaml --json .arm/evidence/discovery.json` validates the selected product and experience profile and emits discovery evidence. `validate --platform web --mode strict --base origin/main --head HEAD [--project .] [--json path] [--markdown path]` classifies the diff, checks policy and evidence, and returns nonzero when required gates lack current, verified reports. `evidence --generate` consumes normalized JSON reports in `.arm/evidence/*.json` after the target commit exists, then emits the commit-bound manifest as a CI artifact. Each report must identify `gate`, `tool`, `result`, `commit`, changed `files`, and `timestamp`; reports are hash-checked and cross-checked. Specialized checks validate these outputs; they do not fabricate browser/device test runs. Add project-specific runner commands in CI before calling evidence validation.

Exit codes: 0 pass/N/A; 1 validation failure; 2 invalid input/configuration; 3 required tool/dependency unavailable; 4 infrastructure or git error. JSON and Markdown outputs are deterministic apart from timestamps.

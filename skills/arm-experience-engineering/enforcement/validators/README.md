# Validators

The CLI validates the included policy and manifest schema keywords, skill/policy pins, git/file hashes, normalized JSON tool reports, timestamps, gate coverage and waivers. Project-specific visual, accessibility, performance, security and native-build validators must run in CI and emit normalized reports. Missing runners or reports fail closed; never synthesize a PASS.

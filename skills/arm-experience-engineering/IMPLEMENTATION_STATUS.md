# Implementation status

Status is evidence-based. `Implemented` means executable behavior exists and was exercised locally; it does not mean every target repository is integrated.

| Capability | Status | Scope / evidence |
|---|---|---|
| Skill identity and modular references | Implemented | Agent Skill v2 identity and progressive platform references |
| Platform Discovery Gate | Partially implemented | CLI validates product type, archetype and characteristics, folds/screens, motion, rendering and shader choices; static/no-fold/no-motion profiles pass, while incompatible combinations fail. Profiles are hashed into compliance manifests. Agent guidance reuses existing profiles for routine edits and asks for fuller discovery only when context is new, material, missing, or contradictory. |
| Web and React Native engineering guidance | Implemented | Platform references, visual motion and accessibility guardrails |
| iOS, Android, Flutter, KMP guidance | Implemented | Engineering references; not platform runtime-tested here |
| Experience/screen and fold catalogs | Implemented | IDs and reusable screen contract |
| Policy and manifest schema checks; distribution pin; CLI | Implemented | CLI uses included schema keywords, PyYAML; `init` pins copied distribution hash |
| Change classification | Implemented | Git paths + content signals + conservative review fallback |
| Manifest/evidence validation | Implemented | `evidence --generate` consumes normalized reports after commit; strict schema, current tool report hashes, git/file/policy/skill binding; no signed CI attestation |
| Waiver validation | Implemented | Scope, expiry, approver and separation of requester/approver checks |
| Local hooks | Implemented | Native git hook templates; bypassable as designed |
| CI provider examples | Partially implemented | GitHub/GitLab/Azure/Jenkins templates invoke core policy; projects must add actual build/test/report-generation jobs and map all required check names |
| Design-system enforcement | Partially implemented | Token JSON validity/basic checks; hardcoded-value and component rules need project adapters (ESLint/SwiftLint/Detekt/Dart analyzers) |
| Visual/accessibility/performance checks | Partially implemented | Fail-closed evidence contract and tool adapters; no browser/emulator/device runtime bundled |
| Branch protection/CODEOWNERS | Partially implemented | Templates/documentation only; admin configuration is external |
| Human governance / protected policy administration | Partially implemented | Approval and separation rules are specified; reviewer identity and host permissions must be enforced externally |
| Desktop | Extension point | Not a priority runtime module |
| Packaging/distribution | Implemented | Reproducible source ZIP; not signed or published to a registry. pip build remains unverified in this network-restricted environment. |
| Required end-to-end scenarios | Partially implemented | 11 executable cases cover a static site with no folds/motion, contradictory profiles, backend N/A, UI missing evidence, uncertainty review, policy version, pinned init and generated evidence. Platform/device and hosted-branch negative scenarios require adopter CI/repository. |
| Trusted pipeline attestations | Not implemented | Define signed provenance adapter per CI and trust root |

Do not present documentation or declarative manifest claims as proof that visual/device validation ran. See [limits](references/GOVERNANCE.md).

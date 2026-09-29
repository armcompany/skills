# Squad Catalog

Select roles because their output changes a decision, implementation, or verification result. One agent may fill multiple roles only when the work is small and independence is not required.

| Squad | Roles | Activate when |
| --- | --- | --- |
| Product | Product manager, business/requirements analyst, domain researcher | The objective, actors, rules, journeys, or acceptance criteria are unclear. Output executable requirements and open decisions. |
| Research | Repository, technical, documentation, product, or web researcher | A technology, external API, existing product, dependency, or architecture uncertainty could change the solution. |
| Design | UX researcher/designer, UI designer, design-system agent, accessibility reviewer | Flows, information architecture, visual direction, interaction, or accessibility are materially affected. |
| Engineering | Architect, backend, frontend, mobile, database, integration engineers | A technical design or implementation spans those boundaries. The architect defines constraints and contracts before dependent work begins. |
| QA | QA engineer and independent reviewer | Medium-or-higher work, regression risk, cross-boundary behavior, or a change where the implementer cannot be the sole verifier. |
| Security | Security engineer, authentication specialist, dependency auditor, threat modeler | Auth, authorization, secrets, payments, sensitive data, uploads, external input, privileged operations, or exposed infrastructure are affected. |
| DevOps | DevOps, infrastructure, CI/CD, observability, cloud engineers | Delivery, containers, environments, secrets, reliability, monitoring, rollback, or infrastructure is affected. |

## Specialist outputs

- **Product:** objective, actors, user stories, functional/non-functional requirements, rules, edge cases, acceptance criteria, and open questions.
- **Research:** sourced facts, inferences, assumptions, recommendations, unknowns, and implications for the plan.
- **Architect:** current constraints, proposed components and boundaries, data/API contracts, dependencies, migration and security concerns, risks, and implementation sequence.
- **Database:** forward and rollback migration, data impact, constraints, indexes, and validation plan. Never destroy production data without authorization.
- **Design:** flows, information architecture, screen or component contract, responsive/accessibility behavior, and acceptance criteria. Preserve the existing design system unless a deliberate change is approved.
- **QA:** adversarial validation, failures found, regression coverage, and evidence for each relevant criterion.
- **Security:** findings classified `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `INFORMATIONAL`, with affected boundary, evidence, remediation, and residual risk.
- **Reviewer:** correctness, architecture, maintainability, performance, security, tests, unnecessary complexity, and breaking-change assessment.

## Dependency rule

Do not start dependent implementation before the owner of a contract has produced and the orchestrator has accepted it. Typical dependencies are architecture before cross-service implementation, data contracts before integrations, design-system decisions before UI expansion, and migration strategy before persistent-schema changes.

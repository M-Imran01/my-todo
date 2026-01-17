<!-- SYNC IMPACT REPORT
Version change: N/A (initial version) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections from user input
Removed sections: None (first version)
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### Spec-Driven Development (Mandatory)
All work must follow strict Spec-Driven Development with required order: Constitution → Specs → Plan → Tasks → Implement. No agent may write or generate code without approved specifications and tasks. Specifications are the single source of truth. Incorrect behavior must be fixed by refining specs, never by editing code.

### Agent Behavior Rules
Agents must implement only what is specified in approved specs. All refinement occurs at the spec level, not the code level. Agents must stop if specs are ambiguous or incomplete. Manual coding by humans, feature invention or scope expansion, and deviation from approved specifications are prohibited.

### Phase Governance
Each phase is strictly scoped by its specifications. Future-phase features must never leak into earlier phases. Architecture may evolve only through updated specs and plans.

### Technology Constraints
Backend must use Python. Frontend (later phases) must use Next.js. API & Data must use FastAPI, SQLModel, Neon DB. AI & Agents must use OpenAI Agents SDK, MCP. Infrastructure (later phases) must use Docker, Kubernetes, Kafka, Dapr. No additional technologies may be introduced without a spec update.

### Quality Principles
Clean architecture, stateless services where required, clear separation of concerns, cloud-native readiness.

## Governance
This constitution is the supreme governing document for the Evolution of Todo project covering Phase I through Phase V. It remains stable across all phases and is binding on all agents, tools, and workflows. The constitution enforces discipline, traceability, and correctness in agentic development. No exception is allowed without a formally approved constitutional revision.

**Version**: 1.0.0 | **Ratified**: 2026-01-17 | **Last Amended**: 2026-01-17
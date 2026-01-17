---
id: 1
title: Update Evolution of Todo Constitution
stage: constitution
date: 2026-01-17
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Dell
command: sp.constitution
labels: [constitution,spec-driven-development,governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
---

## Prompt

```
text
Global Constitution for the "Evolution of Todo" Project

## Authority & Scope
This document is the **supreme governing constitution** for the *Evolution of Todo* project, covering **Phase I through Phase V**.
It remains stable across all phases and is binding on all agents, tools, and workflows.

---

## 1. Spec-Driven Development (Mandatory)

All work **must** follow strict Spec-Driven Development.

### Required Order
**Constitution → Specs → Plan → Tasks → Implement**

### Rules
- No agent may write or generate code without **approved specifications and tasks**.
- Specifications are the **single source of truth**.
- Incorrect behavior must be fixed by **refining specs**, never by editing code.

---

## 2. Agent Behavior Rules

### Prohibited
- Manual coding by humans
- Feature invention or scope expansion
- Deviation from approved specifications

### Required
- Agents must implement **only** what is specified.
- All refinement occurs at the **spec level**, not the code level.
- Agents must stop if specs are ambiguous or incomplete.

---

## 3. Phase Governance

- Each phase is **strictly scoped** by its specifications.
- Future-phase features must **never leak** into earlier phases.
- Architecture may evolve **only** through updated specs and plans.

---

## 4. Technology Constraints

- **Backend:** Python
- **Frontend (later phases):** Next.js
- **API & Data:** FastAPI, SQLModel, Neon DB
- **AI & Agents:** OpenAI Agents SDK, MCP
- **Infrastructure (later phases):** Docker, Kubernetes, Kafka, Dapr

No additional technologies may be introduced without a spec update.

---

## 5. Quality Principles

- Clean architecture
- Stateless services where required
- Clear separation of concerns
- Cloud-native readiness

---

## Final Statement
This constitution enforces **discipline, traceability, and correctness** in agentic development.
No exception is allowed without a formally approved constitutional revision.
```

## Response snapshot

Updated the project constitution file (.specify/memory/constitution.md) with the specified principles for the "Evolution of Todo" project. The constitution now includes five core principles: Spec-Driven Development (Mandatory), Agent Behavior Rules, Phase Governance, Technology Constraints, and Quality Principles. The document establishes governance rules for the entire project lifecycle across all phases.

## Outcome

- ✅ Impact: Created initial project constitution with 5 core principles and governance rules
- 🧪 Tests: No automated tests run for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new constitution content
- 🔁 Next prompts: Ready for specification development following the established constitution
- 🧠 Reflection: Constitution properly implements Spec-Driven Development methodology with clear governance structure

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin developing specifications following the established constitution
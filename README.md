# AskHR — Agentic HR Assistant Platform

An extensible, multi-agent HR assistant built with Python, LangChain,
LangGraph and Amazon Bedrock, with a target deployment architecture
using Amazon Bedrock AgentCore.

> **Project status:** Active development / portfolio project.
> The repository contains an initial application scaffold, domain modules,
> skill documents, configuration and tests. Complete skill loading,
> specialist tool wiring, end-to-end LangGraph execution and AgentCore
> deployment are implementation milestones, not yet verified capabilities.

---

## 1. Project vision

AskHR aims to provide an intelligent HR assistant that can understand
employee questions, route them to appropriate HR capabilities, retrieve
applicable HR policies and provide grounded responses.

The platform follows a modular architecture:

- Python implements business logic and domain services.
- SKILL.md files describe specialist task instructions and constraints.
- LangChain exposes approved Python functions as tools.
- LangGraph orchestrates multi-step workflows and specialist agents.
- Amazon Bedrock provides foundation-model inference.
- Amazon Bedrock AgentCore is the target runtime and agent operations platform.

The initial implementation uses synthetic employee data and demonstration
policies. It is not a production HR system.

## 2. Target architecture

The following diagram describes the intended architecture. Components
marked as planned must be implemented and tested before claiming a
complete AgentCore deployment.

```mermaid
flowchart TD
    USER["Employee / HR User"]
    API["FastAPI Application"]
    RUNTIME["AgentCore Runtime - Planned"]
    SUPERVISOR["LangGraph Supervisor"]
    ROUTER["Intent Router"]
    REGISTRY["Skill Registry and Loader - Planned"]

    USER --> API
    API --> RUNTIME
    RUNTIME --> SUPERVISOR
    SUPERVISOR --> ROUTER
    ROUTER --> REGISTRY

    REGISTRY -.-> BENEFITS_SKILL["Benefits SKILL.md"]
    REGISTRY -.-> LEAVE_SKILL["Leave SKILL.md"]
    REGISTRY -.-> PAYROLL_SKILL["Payroll SKILL.md"]
    REGISTRY -.-> COMPLIANCE_SKILL["Compliance SKILL.md"]

    ROUTER --> BENEFITS["Benefits Workflow"]
    ROUTER --> LEAVE["Leave Workflow"]
    ROUTER --> PAYROLL["Payroll Workflow"]

    BENEFITS_SKILL -.-> BENEFITS
    LEAVE_SKILL -.-> LEAVE
    PAYROLL_SKILL -.-> PAYROLL

    BENEFITS --> TOOLS["LangChain Tool Layer - Planned"]
    LEAVE --> TOOLS
    PAYROLL --> TOOLS

    TOOLS --> SERVICES["Python Domain Services"]
    SERVICES --> PROFILE["Employee Profile"]
    SERVICES --> POLICY["HR Policy Retrieval"]
    SERVICES --> APPROVAL["Authorization and Approval"]
    SERVICES --> ADAPTERS["HR System Adapters"]

    SERVICES --> BEDROCK["Amazon Bedrock"]
    SUPERVISOR --> AUDIT["Audit"]
    SUPERVISOR --> OBS["AgentCore Observability - Planned"]
    SUPERVISOR --> MEMORY["AgentCore Memory - Planned"]
    TOOLS -.-> GATEWAY["AgentCore Gateway - Planned"]
```

### Architecture responsibilities

| Component | Responsibility |
|---|---|
| FastAPI | Application API and request handling |
| AgentCore Runtime | Target hosting environment for the Python agent application |
| LangGraph | Workflow orchestration, routing and state management |
| Skill Registry | Discover and load specialist skill instructions |
| SKILL.md | Describe specialist responsibilities, constraints and procedures |
| LangChain | Wrap approved Python functions as model-callable tools |
| Python Domain Services | Execute business logic and data operations |
| Amazon Bedrock | Foundation-model inference |
| AgentCore Gateway | Target governed access to external tools and APIs |
| AgentCore Identity | Target identity integration |
| AgentCore Memory | Target conversation memory integration |
| AgentCore Observability | Target tracing and operational monitoring |

## 3. How skills connect to executable Python

A skill is not an independent Python agent and is not executable code.

The intended execution relationship is:

```text
skills/benefits/SKILL.md
          |
          v
Python Skill Loader
          |
          v
Skill Registry
          |
          v
LangGraph Benefits Node
          |
          v
LangChain Benefits Tool
          |
          v
Python Benefits Service
          |
          +---- Employee Profile Service
          |
          +---- HR Policy Retrieval Service
          |
          +---- Deterministic Eligibility Rules
          |
          v
Amazon Bedrock
          |
          v
Grounded HR Response
```

The skill provides instructions. The Python application loads those
instructions and associates them with the relevant workflow. LangChain
tools expose explicitly approved Python operations. LangGraph controls
the execution sequence.

A Markdown instruction must never be treated as permission to execute
an arbitrary script or perform an unrestricted business action.

## 4. Skill-to-Python mapping

The following table describes the intended responsibility mapping.
The existence of a skill file and a Python domain module does not
necessarily mean that runtime wiring is complete.

| Skill | Skill file | Existing Python implementation | Status |
|---|---|---|---|
| Intent routing | `skills/intent-routing/SKILL.md` | `app/decision_engine.py`, `app/graph.py` | Initial scaffold |
| HR policy retrieval | `skills/hr-policy-retrieval/SKILL.md` | `app/retrieval.py` | Initial scaffold |
| Privacy and authorization | `skills/privacy-and-authorization/SKILL.md` | `app/audit.py`, planned authorization service | Partial |
| Tool use and approvals | `skills/tool-use-and-approvals/SKILL.md` | Planned approval and tool-control services | To implement |
| Response quality | `skills/response-quality/SKILL.md` | Planned response validator | To implement |
| Employee profile | `skills/employee-profile/SKILL.md` | `app/domains/employee_profile.py` | Initial scaffold |
| Benefits | `skills/benefits/SKILL.md` | `app/domains/benefits.py` | Initial scaffold |
| Leave | `skills/leave/SKILL.md` | `app/domains/leave.py` | Initial scaffold |
| Payroll | `skills/payroll/SKILL.md` | `app/domains/payroll.py` | Initial scaffold |
| Employee lifecycle | `skills/employee-lifecycle/SKILL.md` | `app/domains/lifecycle.py` | Initial scaffold |
| HR compliance | `skills/hr-compliance/SKILL.md` | `app/domains/compliance.py` | Initial scaffold |
| Employee relations | `skills/employee-relations/SKILL.md` | `app/domains/hr_case.py` | Initial scaffold |
| Workforce planning | `skills/workforce-planning/SKILL.md` | `app/domains/workforce.py` | Initial scaffold |

Shared capabilities such as policy retrieval, authorization, audit and
response validation should be reusable services rather than duplicated
inside every specialist agent.

## 5. Repository structure

Current repository structure:

```text
ask-hr-agentic-platform/
│
├── .github/
│   ├── copilot-instructions.md
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── graph.py
│   ├── agents.py
│   ├── bedrock.py
│   ├── decision_engine.py
│   ├── retrieval.py
│   ├── audit.py
│   ├── config.py
│   ├── schemas.py
│   │
│   ├── domains/
│   │   ├── __init__.py
│   │   ├── employee_profile.py
│   │   ├── benefits.py
│   │   ├── leave.py
│   │   ├── payroll.py
│   │   ├── lifecycle.py
│   │   ├── compliance.py
│   │   ├── hr_case.py
│   │   └── workforce.py
│   │
│   └── data/
│       ├── __init__.py
│       ├── employee_demo.py
│       └── policies/
│           ├── benefits_policy.md
│           ├── leave_policy.md
│           └── payroll_policy.md
│
├── skills/
│   ├── intent-routing/SKILL.md
│   ├── hr-policy-retrieval/SKILL.md
│   ├── privacy-and-authorization/SKILL.md
│   ├── tool-use-and-approvals/SKILL.md
│   ├── response-quality/SKILL.md
│   ├── employee-profile/SKILL.md
│   ├── benefits/SKILL.md
│   ├── leave/SKILL.md
│   ├── payroll/SKILL.md
│   ├── employee-lifecycle/SKILL.md
│   ├── hr-compliance/SKILL.md
│   ├── employee-relations/SKILL.md
│   └── workforce-planning/SKILL.md
│
├── config/
│   ├── agent_registry.json
│   └── ui_cards.json
│
├── db/
│   └── 001_init.sql
│
├── docs/
│   ├── architecture.md
│   ├── bedrock.md
│   ├── integration_contracts.md
│   ├── roadmap.md
│   └── security.md
│
├── tests/
│   ├── test_api.py
│   └── test_decision_engine.py
│
├── AGENTS.md
├── CLAUDE.md
├── CONTRIBUTING.md
├── SECURITY.md
├── SKILLS.md
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 6. Target implementation structure

As the application evolves, the following modules are recommended.
These are planned additions, not files claimed to exist today.

```text
app/
├── agentcore_entrypoint.py
│
├── skills/
│   ├── loader.py
│   ├── registry.py
│   └── resolver.py
│
├── tools/
│   ├── employee_tools.py
│   ├── benefits_tools.py
│   ├── leave_tools.py
│   ├── payroll_tools.py
│   └── policy_tools.py
│
├── services/
│   ├── employee_service.py
│   ├── benefits_service.py
│   ├── leave_service.py
│   ├── payroll_service.py
│   ├── policy_retrieval_service.py
│   └── approval_service.py
│
└── governance/
    ├── authorization.py
    ├── action_validator.py
    ├── policy_enforcer.py
    └── audit.py
```

## 7. Next implementation phase

The development strategy is to implement one complete vertical
workflow before expanding to additional HR domains.

### Phase 1 — Skill registry and loader

Deliverables:

- Implement a Python skill loader.
- Discover skill directories and their SKILL.md files.
- Validate required metadata and skill identifiers.
- Implement a registry that resolves a skill by ID.
- Add tests for missing, invalid and duplicate skills.

Acceptance criteria:

- Load the Benefits skill by its registered identifier.
- Return its instruction content and metadata.
- Reject unknown skill identifiers.
- Do not execute arbitrary scripts referenced by skill instructions.

### Phase 2 — Benefits Python tools

Deliverables:

- Implement LangChain tool wrappers.
- Connect tools to existing employee and benefits domain modules.
- Add deterministic eligibility calculations.
- Retrieve applicable demonstration policy evidence.
- Validate tool input and output schemas.

Acceptance criteria:

- Employee context is supplied through trusted application state.
- Eligibility is calculated using explicit business rules.
- The response includes supporting policy evidence.
- Tool calls cannot bypass authorization checks.

### Phase 3 — Complete LangGraph Benefits workflow

Deliverables:

- Implement a supervisor workflow.
- Add a Benefits specialist node.
- Connect skill resolution to the specialist node.
- Connect LangChain tools to the specialist.
- Add error handling, state management and response validation.

Acceptance criteria:

- An employee question reaches the correct workflow.
- The Benefits workflow invokes the expected tools.
- Results are grounded in retrieved policy evidence.
- Invalid or unauthorized requests are rejected or escalated.
- Automated tests cover the complete workflow.

### Phase 4 — Governance and evaluation

Deliverables:

- Authorization checks.
- Approval workflow for sensitive actions.
- Tool execution validation.
- Audit events.
- Prompt-injection and adversarial testing.
- Response grounding and quality evaluation.

Acceptance criteria:

- Model-generated text cannot grant itself permissions.
- Every sensitive tool operation passes deterministic validation.
- Unauthorized operations are blocked before execution.
- Tests cover allowed and denied tool calls.

### Phase 5 — Amazon Bedrock AgentCore deployment

Deliverables:

- Implement a Runtime-compatible Python entry point.
- Package the LangGraph application.
- Configure AgentCore Runtime deployment.
- Integrate AgentCore Identity where needed.
- Configure AgentCore Gateway for selected external tools.
- Add AgentCore Memory where appropriate.
- Enable AgentCore Observability.

Acceptance criteria:

- Application deploys successfully to AgentCore Runtime.
- Runtime accepts and processes a test request.
- Model and tool integrations work in the deployed environment.
- Identity, permissions and operational tracing are validated.

### Phase 6 — Expand HR specialist workflows

Implement and test:

1. Leave management.
2. Payroll enquiries.
3. Employee lifecycle.
4. HR compliance.
5. Employee relations.
6. Workforce planning.

Reuse the established skill-loading, tool, governance and workflow patterns.

## 8. Recommended first end-to-end demonstration

**Use case:** An employee asks:

"Am I eligible for parental leave in India?"

Expected workflow:

1. Receive the employee question.
2. Resolve the employee identity using trusted context.
3. Route the request to the Benefits specialist.
4. Load Benefits skill instructions.
5. Retrieve employee employment context.
6. Retrieve applicable policy evidence.
7. Execute deterministic eligibility rules.
8. Use Amazon Bedrock to formulate a grounded explanation.
9. Validate the response.
10. Return the answer with its policy reference and audit record.

This is the first vertical slice to complete before implementing additional
specialist workflows.

## 9. Engineering principles

- **Modular monolith first:** Avoid unnecessary microservices.
- **Skills are instructions:** Python code owns execution.
- **Deterministic controls:** Authorization and approvals are enforced in code.
- **Least privilege:** Tools receive only the access needed for their operation.
- **Grounded retrieval:** Policy applicability is determined using trusted metadata,
  not vector similarity alone.
- **Human approval:** Sensitive HR transactions require appropriate authorization
  and approval.
- **Auditable execution:** Record tool decisions and relevant workflow events.
- **Synthetic data:** Never commit confidential employee or enterprise information.
- **Honest capability claims:** Do not describe planned or untested features as
  implemented or production-ready.

## 10. Technology stack

| Layer | Technology |
|---|---|
| Language | Python |
| API | FastAPI |
| Agent framework | LangChain |
| Workflow orchestration | LangGraph |
| Foundation models | Amazon Bedrock |
| Target agent hosting | Amazon Bedrock AgentCore Runtime |
| Target tool integration | AgentCore Gateway |
| Target identity | AgentCore Identity |
| Target memory | AgentCore Memory |
| Target observability | AgentCore Observability |
| Configuration | JSON / environment variables |
| Database foundation | SQL schema and application data |
| Testing | pytest |
| Containerization | Docker |

## 11. Running locally

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Configure local environment variables using `.env.example` as a reference.
Never commit real credentials or `.env`.

Start the API:

```powershell
uvicorn app.main:app --reload
```

Run tests:

```powershell
pytest -q
```

Actual runtime functionality depends on completed implementation,
installed dependencies and the required configuration.

## 12. Security and data handling

This project uses demonstration data and is not approved for real employee
records or production HR decisions.

- Do not commit credentials, tokens or confidential employee information.
- Treat model output as untrusted input.
- Validate every tool invocation.
- Apply authorization before sensitive data access.
- Require appropriate approvals for sensitive transactions.
- Record relevant execution and decision events.

See [SECURITY.md](SECURITY.md) for security reporting guidance.

## 13. Project status

| Capability | Current position |
|---|---|
| Repository and project scaffold | Committed |
| HR domain modules | Initial scaffold |
| 13 skill instruction files | Committed |
| Skill registry and runtime loader | To implement |
| LangChain domain tool wrappers | To implement / verify |
| Complete LangGraph workflow | To implement / verify |
| Bedrock integration | Initial scaffold; live integration to verify |
| AgentCore Runtime deployment | To implement |
| AgentCore Gateway integration | To implement |
| AgentCore Identity integration | To implement |
| AgentCore Memory integration | To implement |
| End-to-end evaluation | To implement |

---

**AskHR is an independent architecture and engineering project.**
It is not a production HR platform, and its demonstration data and
capabilities must not be represented as a live enterprise deployment.

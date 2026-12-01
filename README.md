# AskHR — Agentic HR Assistant Platform

An independent Python-based agentic HR assistant engineering project demonstrating skill-driven workflow orchestration with **FastAPI, LangGraph, LangChain tools and Amazon Bedrock integration scaffolding**.

AskHR currently includes an executable Benefits workflow, a Markdown skill loader and registry, deterministic intent routing, a LangChain Benefits tool, Python domain logic, policy evidence handling, audit events and automated tests.


>
> **Scope:** This is a portfolio using synthetic employee and policy data as the real data could not be put here as this a public repo. It is implmented on production HR system. Employee authentication, live enterprise integrations and AgentCore deployment are not yet implemented.

---

## Architecture

### Implemented request path

The diagram below represents the current application path. The Benefits route is implemented end to end through the Python domain service. The general HR route uses the existing policy-answering path. External HR systems and authenticated identity are not implied.

```mermaid
flowchart TD
    U["Employee query (demo API request)"] --> API["FastAPI /chat"]
    API --> DE["Deterministic Decision Engine"]
    DE --> ROUTE{"Intent route"}
    ROUTE -->|"Benefits"| LG["LangGraph Benefits workflow"]
    ROUTE -->|"Other / general HR"| SUP["Supervisor policy workflow"]

    LG --> SR["Skill Registry"]
    SR --> BL["Benefits SKILL.md"]
    SR --> PR["HR Policy Retrieval SKILL.md"]
    LG --> TOOL["LangChain Benefits Assessment Tool"]
    TOOL --> DS["Python Benefits Domain Service"]
    DS --> EMP["Synthetic employee context"]
    DS --> POL["Demo benefits policy evidence"]
    DS --> REVIEW["Evidence-backed response + human-review flag"]

    SUP --> RET["Policy retrieval"]
    RET --> BEDROCK["Amazon Bedrock adapter"]
    SUP --> ANSWER["Policy response / configured fallback"]

    API --> AUDIT["Audit event"]
```

### Target enterprise integration context

The following are integration targets, not claims of completed deployment:

```mermaid
flowchart TB
    USER["Employee / HR user"] --> ID["OIDC identity provider<br/>e.g. Microsoft Entra ID"]
    ID --> API["AskHR API<br/>FastAPI + authorization"]
    API --> GRAPH["LangGraph supervisor<br/>skills + specialist workflows"]
    GRAPH --> LLM["Amazon Bedrock models"]

    GRAPH --> RETRIEVAL["Hybrid retrieval layer"]
    RETRIEVAL --> OS["Amazon OpenSearch Serverless<br/>vector / semantic search"]
    RETRIEVAL --> NEPTUNE["Amazon Neptune<br/>HR knowledge graph"]
    OS --> RRF["Rank fusion / grounded context"]
    NEPTUNE --> RRF
    RRF --> GRAPH

    GRAPH --> TOOLS["Governed tools / MCP integration"]
    TOOLS --> SF["SAP SuccessFactors<br/>HRIS / employee / leave data"]
    TOOLS --> SN["ServiceNow HRSD<br/>HR cases / service workflows"]

    GRAPH -. target hosting .-> AC["Amazon Bedrock AgentCore Runtime"]
    AC -. planned .-> GW["AgentCore Gateway"]
    AC -. planned .-> MEM["AgentCore Memory"]
    AC -. planned .-> OBS["AgentCore Observability"]
    API --> AUDIT["Audit / operational telemetry"]
    GRAPH --> AUDIT
```

## Implemented capabilities

| Capability | Implementation in this repository | Status |
|---|---|---|
| HTTP application | FastAPI health and chat endpoints | Implemented |
| Intent classification | Deterministic phrase-based decision engine | Implemented |
| Skill definitions | 13 Markdown `SKILL.md` instruction files | Implemented |
| Skill loader | Reads and validates Markdown skill documents and optional frontmatter | Implemented |
| Skill registry | Discovers, loads and resolves skills by ID | Implemented |
| Benefits workflow | LangGraph specialist node with skill resolution | Implemented |
| Benefits tool | LangChain Core tool wrapper | Implemented |
| Benefits domain operation | Python service returns available context, policy evidence and review outcome | Implemented |
| Policy handling | Demo policy retrieval and evidence passed through the workflow | Implemented; limited demo retrieval |
| Human-review outcome | API response carries `requires_human_review` | Implemented |
| Audit event | Application records chat request events | Implemented |
| Automated tests | API, decision engine, skills and Benefits workflow tests | 17 passing |
| Code quality | Ruff lint checks | Passing |
| Amazon Bedrock | Converse API adapter with configuration-based invocation | Adapter implemented; live invocation environment-dependent |
| Employee authentication and authorization | Trusted identity, token validation and resource-level authorization | Not implemented |
| SAP SuccessFactors / ServiceNow HRSD | Live vendor API adapters | Not implemented; synthetic adapter contracts only |
| Amazon Bedrock AgentCore Runtime | Runtime packaging, deployment and live runtime verification | Not implemented |
| AgentCore Gateway, Identity, Memory and Observability | AgentCore service integrations | Not implemented |
| Vector retrieval | Amazon OpenSearch Serverless for policy and HR-content embeddings | Target architecture; not implemented |
| Knowledge graph | Amazon Neptune for employee, role, policy, benefit and organizational relationships | Target architecture; not implemented |
| Hybrid GraphRAG | OpenSearch semantic retrieval + Neptune graph context + rank fusion (e.g. RRF) | Target architecture; not implemented |
| HRIS integration | SAP SuccessFactors for authoritative employee and HR transaction data | Target architecture; not implemented |
| HR service integration | ServiceNow HRSD for HR cases, requests and escalations | Target architecture; not implemented |
| Enterprise identity | OIDC/OAuth 2.0 identity provider (e.g. Microsoft Entra ID) | Target architecture; authentication not implemented |
| Persistent application data | PostgreSQL; pgvector where appropriate | Target architecture; not implemented |\n| Integration contracts | Provider-neutral Python protocols for employee, leave and HR case services | Implemented |\n| Synthetic enterprise adapters | In-memory SAP-like and ServiceNow-like adapters | Implemented for demo/testing only |\n| MCP servers | Official MCP Python SDK v2; stdio servers for SAP-like reads and ServiceNow-like mock cases | Implemented as local demo servers; not connected to live systems |

**Important capability boundary:** The Benefits workflow does not calculate legal or contractual parental-leave eligibility. The current synthetic policy explicitly does not establish eligibility, so the workflow abstains and requests HR review rather than inventing a decision. The request-body `employee_id` is a demo record selector, not authenticated identity.

## Skills and execution model

Skills are Markdown instructions, not executable agents or permission grants. The application loads skill content, resolves it through the registry and associates it with an explicit workflow. Python code owns execution; LangChain exposes approved operations as tools; LangGraph manages workflow state and routing.

```text
skills/
├── intent-routing/SKILL.md
├── hr-policy-retrieval/SKILL.md
├── privacy-and-authorization/SKILL.md
├── tool-use-and-approvals/SKILL.md
├── response-quality/SKILL.md
├── employee-profile/SKILL.md
├── benefits/SKILL.md
├── leave/SKILL.md
├── payroll/SKILL.md
├── employee-lifecycle/SKILL.md
├── hr-compliance/SKILL.md
├── employee-relations/SKILL.md
└── workforce-planning/SKILL.md

app/
├── main.py
├── graph.py
├── decision_engine.py
├── agents.py
├── bedrock.py
├── retrieval.py
├── audit.py
├── skills/
│   ├── loader.py
│   └── registry.py
├── tools/
│   └── benefits.py
├── domains/
│   ├── benefits.py
│   ├── employee_profile.py
│   ├── leave.py
│   ├── payroll.py
│   ├── lifecycle.py
│   ├── compliance.py
│   ├── hr_case.py
│   └── workforce.py
└── data/
    ├── employee_demo.py
    └── policies/
        ├── benefits_policy.md
        ├── leave_policy.md
        └── payroll_policy.md
```

The additional domain modules and skill definitions establish the domain structure; they should not be confused with fully implemented specialist workflows.

## Run the Benefits API demonstration

### 1. Set up the environment

PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

### 2. Start the API

```powershell
uvicorn app.main:app --reload
```

Interactive API documentation is available at:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/health

### 3. Submit a Benefits question

Open a second PowerShell terminal in the repository:

```powershell
$body = @{
    message = "Am I eligible for parental leave?"
    employee_id = "E1001"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/chat" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

The request is routed to the Benefits workflow. The workflow resolves the Benefits and HR Policy Retrieval skills, invokes the LangChain Benefits tool, calls the Python domain service and returns the available synthetic policy evidence with a human-review outcome.

Because the demo policy does not define parental-leave eligibility, AskHR must not claim that the employee is eligible or ineligible.

> **Demo security note:** `employee_id` is supplied in the request body solely to select a synthetic demo record. This endpoint does not authenticate the caller or establish entitlement to real employee data.

## Test and lint

Run the automated tests:

```powershell
python -m pytest -q
```

Run Ruff:

```powershell
ruff check app/domains/benefits.py app/tools app/graph.py app/main.py app/decision_engine.py tests
```

Latest recorded development verification: **17 tests passed** and **Ruff checks passed**.

## MCP servers and enterprise tool contracts\n\nThe repository now includes a first executable integration foundation: provider-neutral Python contracts, synthetic SAP-like and ServiceNow-like adapters, and two local MCP servers using the official MCP Python SDK v2. The SAP-like server exposes read-only employee-profile and leave-balance tools. The ServiceNow-like server exposes synthetic HR case create/read tools; creation requires an explicit confirmation flag and idempotency key. These are local demonstrations only—not live vendor connectors. The main LangGraph workflow does not yet invoke these MCP servers, and employee authentication/record-level authorization remains unimplemented. See [MCP and enterprise tool integration foundation](docs/mcp_and_enterprise_tools.md) for run instructions and security boundaries.\n\n## Technology stack and enterprise integrations

The stack is presented in two groups so that the portfolio distinguishes working code from the intended enterprise design.

### Implemented in this repository

| Area | Technology | Current use |
|---|---|---|
| Language and API | Python, FastAPI, Pydantic | API and request/response contracts |
| Agent orchestration | LangGraph | Executable Benefits workflow and supervisor path |
| Agent tools | LangChain Core | Typed Benefits tool wrapper |
| Agent instructions | Markdown `SKILL.md`, Python skill loader and registry | Skill discovery and workflow context |
| Foundation model integration | Amazon Bedrock Converse API adapter | Adapter is present; live invocation depends on AWS configuration |
| Application logic | Python domain services | Benefits assessment and existing domain scaffolding |
| Enterprise tool contracts | Python Protocol interfaces | Employee directory, leave and HR-case service boundaries |\n| Enterprise demo adapters | Synthetic in-memory Python adapters | SAP-like employee/leave reads and ServiceNow-like HR case operations |\n| MCP servers | Official MCP Python SDK v2 | Local stdio demo servers; no live vendor connectivity |\n| Testing and quality | pytest, Ruff | Automated tests and linting |
| Packaging | Docker | Container build configuration |

### Target enterprise technology architecture

| Area | Target technology | Intended responsibility | 
|---|---|---|---|
| Vector database | **Amazon OpenSearch Serverless** | Embedding storage, semantic search and HR policy retrieval | 
| Knowledge graph | **Amazon Neptune** | Employee, role, department, policy, benefit and organizational relationships |
| Hybrid retrieval | **OpenSearch + Neptune + Reciprocal Rank Fusion (RRF)** | Combine semantic matches with graph-derived context and rank evidence |
| HRIS | **SAP SuccessFactors** | Authoritative employee profile, employment, leave and HR data | 
| HR service management | **ServiceNow HRSD** | HR cases, employee service requests, escalations and case status | 
| Enterprise identity | **OIDC / OAuth 2.0; Microsoft Entra ID as an example IdP** | Authentication, token validation and employee identity propagation | 
| Agent runtime | **Amazon Bedrock AgentCore Runtime** | Managed execution and hosting of agent workflows | 
| Tool connectivity | **Amazon Bedrock AgentCore Gateway / MCP** | Governed connectivity to approved enterprise tools and APIs | 
| Agent memory | **Amazon Bedrock AgentCore Memory** | Managed conversational and task memory where appropriate | 
| Observability | **AgentCore Observability, CloudWatch and OpenTelemetry** | Tracing, monitoring, audit correlation and operational diagnostics | 
| Application persistence | **PostgreSQL; pgvector where appropriate** | Application state, configuration and selected vector workloads | 

**Architecture note:** OpenSearch and Neptune have distinct roles: OpenSearch supports vector/semantic retrieval, while Neptune represents connected HR domain entities and relationships. The hybrid retrieval layer can combine both result sets (for example, with RRF) before supplying grounded context to a workflow. SAP SuccessFactors and ServiceNow HRSD remain authoritative external systems accessed through explicitly authorized integration tools; they are not replaced by the graph or vector stores.

These are selected target technologies, not evidence of deployed services or completed connectors. The implementation-status table above is the source of truth for what currently runs in this repository.

## Engineering principles

- **Modular monolith first:** keep domain boundaries clear without introducing unnecessary services.
- **Skills are instructions:** Markdown does not execute code or grant permissions.
- **Deterministic business logic:** use application code for validation and business rules.
- **Least privilege:** tool access must be explicitly authorized.
- **Grounded HR responses:** do not infer eligibility from incomplete or inapplicable policy evidence.
- **Human review:** escalate HR decisions when authoritative context or policy rules are missing.
- **Auditable execution:** record relevant request and workflow events.
- **Synthetic data only:** do not commit confidential employee or enterprise information.
- **Accurate capability claims:** distinguish tested implementation from integration targets.

## Project boundaries

AskHR is an independent architecture and engineering showcase. It is not affiliated with or endorsed by an employer or HR software vendor. It is not approved for real employee records, employment decisions or production HR transactions.

The repository's AgentCore and enterprise-system diagrams communicate the intended integration architecture. They do not indicate that those services have been deployed or verified.

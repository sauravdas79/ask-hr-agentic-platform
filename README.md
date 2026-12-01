# AskHR — Agentic HR Assistant Platform

An independent Python portfolio project demonstrating skill-driven HR workflows with **FastAPI, LangGraph, LangChain tools, Amazon Bedrock integration scaffolding and local MCP demo servers**.

AskHR currently includes an executable Benefits workflow, Markdown skill loading and registry, deterministic intent routing, a LangChain Benefits tool, synthetic domain data, audit events, provider-neutral enterprise integration contracts, demo adapters and two local MCP servers.

> **Portfolio scope:** AskHR uses synthetic employee and policy data. It is an architecture and engineering showcase, not a production HR system. The local MCP servers use demo adapters; live SAP SuccessFactors and ServiceNow HRSD connectors, authenticated employee identity, record-level authorization, and LangGraph-to-MCP invocation are not yet implemented.

---

## Architecture

### Implemented application request path

This diagram describes the current application path. The Benefits workflow is executable end to end using synthetic data. External HR systems and authenticated identity are not implied.

~~~mermaid
flowchart TD
    U["Employee query (demo API request)"] --> API["FastAPI /chat"]
    API --> DE["Deterministic decision engine"]
    DE --> ROUTE{"Intent route"}
    ROUTE -->|"Benefits"| LG["LangGraph Benefits workflow"]
    ROUTE -->|"Other / general HR"| SUP["Supervisor policy workflow"]
    LG --> SR["Skill registry"]
    SR --> BL["Benefits SKILL.md"]
    SR --> PR["HR Policy Retrieval SKILL.md"]
    LG --> TOOL["LangChain Benefits assessment tool"]
    TOOL --> DS["Python Benefits domain service"]
    DS --> EMP["Synthetic employee context"]
    DS --> POL["Demo benefits policy evidence"]
    DS --> REVIEW["Evidence-backed response + human-review flag"]
    SUP --> RET["Policy retrieval"]
    RET --> BEDROCK["Amazon Bedrock adapter"]
    SUP --> ANSWER["Policy response / configured fallback"]
    API --> AUDIT["Audit event"]
~~~

### Proposed target architecture: governed MCP enterprise integration

The recommended target design separates agent reasoning, enterprise tool governance, MCP transport, vendor adapters and authoritative HR systems. It is not a claim that the complete path is implemented.

~~~mermaid
flowchart TB
    USER["Employee / HR user<br/>Chat interface + authenticated identity"]
    GRAPH["LangGraph supervisor and specialist workflows<br/>Skills · intent routing · workflow state"]
    GOV["Enterprise tool integration layer<br/>Tool schemas · identity propagation · authorization<br/>Approval · audit · idempotency"]
    CLIENT["MCP client / tool gateway<br/>Discovers and invokes approved MCP tools"]
    SAPMCP["SAP MCP server<br/>SuccessFactors adapter"]
    SNMCP["ServiceNow MCP server<br/>HRSD adapter"]
    SAP["SAP SuccessFactors<br/>Authoritative HRIS"]
    SN["ServiceNow HRSD<br/>Authoritative HR service system"]
    USER --> GRAPH
    GRAPH --> GOV
    GOV --> CLIENT
    CLIENT --> SAPMCP
    CLIENT --> SNMCP
    SAPMCP --> SAP
    SNMCP --> SN
~~~

**Implementation status:** Local SAP-like and ServiceNow-like MCP demo servers exist. They expose synthetic operations and run over stdio. The MCP client/tool gateway, governed LangGraph invocation path, identity propagation, authorization and approval enforcement, and live vendor adapters remain target capabilities.

### Proposed retrieval architecture

~~~mermaid
flowchart LR
    QUERY["HR question"] --> HYBRID["Hybrid retrieval"]
    HYBRID --> OS["Amazon OpenSearch Serverless<br/>Vector / semantic retrieval"]
    HYBRID --> NEP["Amazon Neptune<br/>HR knowledge graph"]
    OS --> FUSION["Rank fusion (e.g. RRF)<br/>Grounded context"]
    NEP --> FUSION
    FUSION --> WORKFLOW["LangGraph workflow"]
    WORKFLOW --> MODEL["Amazon Bedrock"]
~~~

OpenSearch supports semantic/vector retrieval; Neptune represents connected HR entities and relationships. Their results can be combined before grounded context is supplied to a workflow. These are target components, not currently deployed services.

## Enterprise tool capability model

Tools should represent bounded business capabilities rather than unrestricted vendor API access. This is the proposed catalogue, not a claim that every operation is implemented.

### SAP SuccessFactors

| Tool | Business operation | Access / control |
|---|---|---|
| <code>get_employee_profile</code> | Retrieve employee profile | Read; employee-scoped authorization |
| <code>get_employment_details</code> | Retrieve employment and organizational details | Read; employee-scoped authorization |
| <code>get_leave_balance</code> | Retrieve available leave balance | Read; employee-scoped authorization |
| <code>get_leave_history</code> | Retrieve leave history | Read; employee-scoped authorization |
| <code>submit_leave_request</code> | Submit a validated leave request | Write; policy checks and explicit confirmation |
| <code>get_benefits_context</code> | Retrieve applicable benefits-plan context | Read; employee-scoped authorization |

### ServiceNow HRSD

| Tool | Business operation | Access / control |
|---|---|---|
| <code>create_hr_case</code> | Create an HR service case | Write; confirmation, authorization and idempotency |
| <code>get_hr_case_status</code> | Retrieve case status | Read; case-level authorization |
| <code>get_employee_hr_cases</code> | Retrieve authorized employee cases | Read; employee-scoped authorization |
| <code>add_hr_case_comment</code> | Add a case comment | Write; case-level authorization |
| <code>escalate_hr_case</code> | Escalate an existing case | Write; policy-controlled |
| <code>get_hr_service_catalog</code> | Retrieve available HR services | Read; service visibility rules |

**Current demo-server coverage:** the SAP-like MCP server exposes <code>get_employee_profile</code> and <code>get_leave_balance</code>. The ServiceNow-like MCP server exposes <code>create_hr_case</code> and <code>get_hr_case</code> (the demo equivalent of case-status retrieval). The remaining catalogue entries are proposed extensions.

Agents must not receive unrestricted SAP OData or ServiceNow REST access. They should only request registered business operations, with application-controlled authorization before execution. MCP standardizes tool discovery and invocation; it does not provide the enterprise authorization model by itself.

## Example workflow: employee leave request

An employee asks: “How many annual leave days do I have, and can you submit leave for next Monday?”

1. The leave skill supplies workflow instructions and required information.
2. LangGraph identifies the leave-balance lookup and possible leave-request operation.
3. The workflow requests <code>get_leave_balance</code>.
4. The application-controlled tool boundary validates caller identity and employee-level access.
5. The SAP MCP server invokes the SuccessFactors adapter and returns the result.
6. The workflow validates requested dates, available balance and applicable policy.
7. The employee explicitly confirms the proposed submission.
8. The authorized write operation submits the request through the SAP connector.
9. The outcome, approval context and correlation information are recorded in the audit trail.

This is a **target workflow illustration**, not an executable end-to-end MCP flow. The local MCP servers are independently runnable demos; LangGraph does not yet invoke them.

**Governing principle:** the LLM may propose an operation; deterministic application controls decide whether it is authorized and may execute.

## Implemented capabilities and status

| Capability | Current implementation | Status |
|---|---|---|
| HTTP application | FastAPI health and chat endpoints | Implemented |
| Intent routing | Deterministic phrase-based decision engine | Implemented |
| Skill definitions | 13 Markdown <code>SKILL.md</code> files | Implemented |
| Skill loader and registry | Loads, validates, discovers and resolves skills | Implemented |
| Benefits workflow | LangGraph specialist workflow | Implemented |
| Benefits tool | LangChain Core tool wrapper | Implemented |
| Benefits domain operation | Python service using synthetic employee and policy context | Implemented |
| Human-review outcome | API response includes <code>requires_human_review</code> | Implemented |
| Audit event | Application records chat request events | Implemented |
| Bedrock adapter | Converse API adapter; live invocation depends on AWS configuration | Adapter implemented |
| Integration contracts | Python protocols for employee, leave and HR-case services | Implemented |
| Synthetic vendor adapters | In-memory SAP-like and ServiceNow-like demo adapters | Implemented for demo/testing |
| MCP servers | Official MCP Python SDK v2; local stdio demo servers | Implemented; synthetic data only |
| MCP client in LangGraph | Discovery and invocation of MCP tools from workflows | Not implemented |
| Enterprise identity and authorization | OIDC token validation and employee/case-level authorization | Not implemented |
| Live SAP SuccessFactors / ServiceNow HRSD | Vendor API clients and tenant connectivity | Not implemented |
| OpenSearch / Neptune / Hybrid GraphRAG | Vector + graph retrieval and rank fusion | Target architecture |
| Bedrock AgentCore | Runtime, Gateway, Memory and Observability integration | Target architecture |
| PostgreSQL / pgvector | Persistent application data and selected vector workloads | Target architecture |

**Benefits policy boundary:** the current synthetic policy does not establish parental-leave eligibility. The Benefits workflow abstains and requests HR review rather than inventing a decision. The request-body <code>employee_id</code> is only a demo record selector, not authenticated identity.

## How skills, tools and workflows fit together

Skills are Markdown instructions, not executable agents or permission grants. The application loads skill content, resolves it through the registry and associates it with an explicit workflow. Python code owns business execution; LangChain exposes approved operations as tools; LangGraph manages workflow state and routing; MCP provides a protocol for discovering and invoking tools across process boundaries.

### Repository structure

~~~text
app/
├── main.py
├── graph.py
├── decision_engine.py
├── agents.py
├── bedrock.py
├── retrieval.py
├── audit.py
├── integrations/
│   ├── contracts.py
│   ├── demo_adapters.py
│   └── registry.py
├── mcp_servers/
│   ├── sap_server.py
│   └── servicenow_server.py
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
~~~

The additional domain modules and skill definitions establish domain structure; they should not be confused with fully implemented specialist workflows.

## Run the demonstration

### 1. Set up the environment

PowerShell:

~~~powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
~~~

### 2. Start the API

~~~powershell
uvicorn app.main:app --reload
~~~

- API documentation: http://127.0.0.1:8000/docs
- Health endpoint: http://127.0.0.1:8000/health

### 3. Submit a Benefits question

~~~powershell
$body = @{
    message = "Am I eligible for parental leave?"
    employee_id = "E1001"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/chat" -Method Post -ContentType "application/json" -Body $body
~~~

The request is routed to the Benefits workflow. It resolves the Benefits and HR Policy Retrieval skills, invokes the LangChain Benefits tool, calls the Python domain service and returns available synthetic policy evidence with a human-review outcome.

### 4. Run the local MCP demo servers

Run each server in its own terminal:

~~~powershell
python -m app.mcp_servers.sap_server
~~~

~~~powershell
python -m app.mcp_servers.servicenow_server
~~~

These servers use synthetic in-memory adapters and stdio transport. They are protocol demonstrations, not live SAP or ServiceNow integrations. See [MCP and enterprise tool integration foundation](docs/mcp_and_enterprise_tools.md) for details.

> **Demo security note:** the current API does not authenticate the caller or establish entitlement to real employee data. Do not connect these demo endpoints or servers to real HR records.

## Test and lint

~~~powershell
python -m pytest -q
ruff check .
~~~

Latest local verification: **21 tests passed** and **Ruff checks passed**.

## Technology stack

### Implemented in this repository

| Area | Technology | Current use |
|---|---|---|
| Language and API | Python, FastAPI, Pydantic | API and request/response contracts |
| Agent orchestration | LangGraph | Executable Benefits workflow and supervisor path |
| Agent tools | LangChain Core | Benefits tool wrapper |
| Agent instructions | Markdown <code>SKILL.md</code>, Python loader and registry | Skill discovery and workflow context |
| Foundation model integration | Amazon Bedrock Converse API adapter | Adapter present; live invocation depends on AWS configuration |
| Enterprise tool contracts | Python Protocol interfaces | Employee, leave and HR-case boundaries |
| Demo enterprise adapters | Synthetic in-memory Python adapters | SAP-like reads and ServiceNow-like HR case operations |
| MCP | Official MCP Python SDK v2 | Local stdio demo servers |
| Testing and quality | pytest, Ruff | Automated tests and linting |
| Packaging | Docker | Container build configuration |

### Target enterprise technology architecture

| Area | Target technology | Intended responsibility |
|---|---|---|
| Vector database | Amazon OpenSearch Serverless | Embedding storage and semantic HR-content retrieval |
| Knowledge graph | Amazon Neptune | Employee, role, department, policy and organizational relationships |
| Hybrid retrieval | OpenSearch + Neptune + Reciprocal Rank Fusion (RRF) | Combine semantic matches with graph-derived context |
| HRIS | SAP SuccessFactors | Authoritative employee, employment and leave data |
| HR service management | ServiceNow HRSD | HR cases, service requests and escalations |
| Enterprise identity | OIDC / OAuth 2.0; Microsoft Entra ID as an example | Authentication and identity propagation |
| Agent runtime | Amazon Bedrock AgentCore Runtime | Managed workflow execution and hosting |
| Tool connectivity | MCP; optionally AgentCore Gateway | Governed connectivity to approved enterprise tools |
| Agent memory | Amazon Bedrock AgentCore Memory | Conversational and task memory where appropriate |
| Observability | AgentCore Observability, CloudWatch and OpenTelemetry | Tracing, monitoring and operational diagnostics |
| Application persistence | PostgreSQL; pgvector where appropriate | Application state and selected vector workloads |

## Engineering and security principles

- **No arbitrary API calls:** agents request registered business operations, not unrestricted vendor API access.
- **Identity propagation:** derive employee identity from a validated principal, not an LLM-generated employee ID.
- **Read/write separation:** reading a leave balance differs from submitting a leave request.
- **Explicit confirmation:** require confirmation for consequential write operations.
- **Authorization before execution:** the MCP server and integration boundary must not trust the agent to authorize its own request.
- **Auditability:** record caller, tool, resource, decision, approval and execution outcome.
- **Idempotency:** protect write operations from duplicate execution on retries.
- **Fail closed:** if identity, authorization or required validation is unavailable, do not execute.
- **Grounded HR responses:** do not infer eligibility from incomplete or inapplicable policy evidence.
- **Synthetic data only:** do not commit confidential employee or enterprise information.
- **Accurate capability claims:** distinguish tested implementation from target architecture.

## Project boundaries

AskHR is an independent architecture and engineering showcase. It is not affiliated with or endorsed by an employer or HR software vendor. It is not approved for real employee records, employment decisions or production HR transactions.

The enterprise and AgentCore diagrams communicate the intended architecture. They do not indicate that those services have been deployed or verified.

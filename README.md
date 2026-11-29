# AskHR — Agentic HR Assistant Platform

An independent portfolio project demonstrating an extensible, employee-facing HR assistant built with Python, FastAPI, AWS Bedrock integration points, deterministic intent routing, and a LangGraph orchestration foundation.

> **Project status:** early MVP starter scaffold, not production-ready. The included retrieval implementation is lexical/demo-grade, integrations are mocked, and live AWS Bedrock calls, dependency installation, end-to-end execution, and tests have not yet been verified.

## Portfolio and data-use notice

This repository is an independently created demonstration project. It is not affiliated with, endorsed by, or representative of any current or former employer, customer, or HR software vendor. All employee records and policy examples are synthetic. Do not add real employee information, confidential company policies, credentials, or proprietary integration details.

## Current scope

- FastAPI chat and health endpoints
- Deterministic routing for selected common HR intents before LLM use
- Optional AWS Bedrock Converse adapter, controlled through environment configuration
- HR domain/agent registry as an extension point
- Synthetic employee data and sample HR policy documents
- Audit event interface and security design notes
- PostgreSQL/pgvector schema starter

## Quick start (Windows PowerShell)

```powershell
cd .\\ask-hr-agentic-platform
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Tests

```powershell
pytest
```

Tests are included but have not yet been executed or verified for this release.

## AWS Bedrock

Set `BEDROCK_ENABLED=true`, `AWS_REGION`, and `BEDROCK_MODEL_ID`. Configure AWS credentials using a supported AWS profile/role/credential chain. Never commit AWS keys or other secrets.

## Security boundary

Intent classification is a routing aid, not an authorization decision. Never authorize payroll actions, benefits eligibility, leave approval, employee-data disclosure, or HR case actions based solely on model output. Enforce identity, tenant, role, employee relationship, policy applicability, approval, and audit checks in trusted server-side services before any write or sensitive read.

## Known limitations and next steps

1. Replace lexical retrieval with hybrid full-text + pgvector retrieval and metadata filters.
2. Implement domain-specific LangGraph nodes and typed workflow state.
3. Add real identity/authorization integration and employee-scoped data access.
4. Implement ServiceNow HRSD and SAP SuccessFactors adapters behind interfaces.
5. Add evaluation datasets, adversarial tests, observability, and load tests.

## Disclaimer

This repository is a learning and portfolio demonstration. Feature names and integration references describe intended architecture or extension points; they do not imply certified integrations, production deployment, or validated security guarantees.

## Agent Skills and Development Instructions

AskHR includes repository-wide AI coding instructions and specialist agent skill specifications.

| File | Purpose |
|---|---|
| AGENTS.md | Repository-wide development rules |
| CLAUDE.md | Claude Code instructions |
| SKILLS.md | Skill catalogue |
| CONTRIBUTING.md | Contributor workflow |
| SECURITY.md | Security policy |
| .github/copilot-instructions.md | GitHub Copilot guidance |

### Specialist Agent Skills

The `skills/` directory contains specifications for:
- Intent Routing
- HR Policy Retrieval
- Privacy and Authorization
- Tool Use and Approvals
- Response Quality
- Employee Profile
- Benefits
- Leave
- Payroll
- Employee Lifecycle
- HR Compliance
- Employee Relations
- Workforce Planning

**Important:** Skill Markdown files describe intended agent behavior. They are not automatically loaded or enforced by the current MVP. Authorization, approvals, and tool execution controls must be implemented in trusted Python services.


# AGENTS.md — AskHR Repository Instructions

## Project Purpose
AskHR is an independent portfolio demonstration of an enterprise-oriented multi-agent HR assistant. It is not affiliated with any employer or HR software vendor. Use synthetic data only.

## Technology
- Python 3.11+
- FastAPI
- LangGraph
- AWS Bedrock through provider adapters
- Pydantic
- PostgreSQL / pgvector as a planned retrieval target

## Engineering Rules
1. Never introduce real employee data, confidential HR policies, or production credentials.
2. Treat model output and intent classification as untrusted.
3. LLM output must never independently authorize a transaction.
4. Enforce identity, tenant, employee scope, permissions, policy, approval, and audit checks in trusted server-side code.
5. Use typed Pydantic schemas at API and workflow boundaries.
6. Keep domain logic separate from API routes, orchestration, retrieval, and provider adapters.
7. Keep provider-specific implementations behind interfaces.
8. Never claim a feature, integration, benchmark, or security guarantee is complete unless verified.
9. Add tests for every behavior change, including negative authorization tests.
10. Do not log secrets or unnecessary employee-sensitive information.

## Before Making Changes
- Read README.md.
- Read docs/architecture.md and docs/security.md.
- Read the relevant skills/*/SKILL.md.
- Inspect existing implementation before editing.
- Preserve existing API contracts unless explicitly asked to change them.

## Quality Checks
Run:
- ruff check .
- pytest

Report honestly when checks have not been run or dependencies are unavailable.

## Definition of Done
- Code is linted.
- Tests cover expected and failure behavior.
- Configuration is documented in .env.example.
- No secrets are committed.
- Documentation matches actual implementation.
- New agent capabilities include inputs, outputs, permissions, denial conditions, and evaluation cases.

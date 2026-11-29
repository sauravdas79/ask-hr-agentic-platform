# Security and trust boundaries

- Treat prompts, retrieved documents, tool outputs, and model responses as untrusted.
- Authenticate every request; derive employee identity from trusted identity claims, not a user-supplied employee_id.
- Enforce row/record-level authorization before sensitive retrieval.
- Separate read permissions from write permissions.
- Require explicit confirmation and applicable human approval for transactions.
- Validate schemas, allowed fields, policy version/effective date, and idempotency before writes.
- Apply data minimization, retention controls, encryption, and redaction.
- Record actor, decision, policy version, tool/action, outcome, and correlation ID in tamper-resistant audit storage.
- Never treat intent confidence or an LLM answer as authorization.
- Run prompt-injection, data-exfiltration, cross-employee access, and tool-abuse tests before production.

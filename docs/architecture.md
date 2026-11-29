# Architecture overview

The MVP is a modular monolith: FastAPI edge, deterministic decision engine, LangGraph supervisor seam, HR domain agent registry, retrieval service, Bedrock adapter, synthetic data, and audit event writer.

## Target request flow
1. Authenticate employee and resolve employee/tenant context.
2. Apply deterministic policy and risk checks.
3. Route known low-risk intents without invoking an LLM.
4. Retrieve applicable policy/data with metadata constraints.
5. Use Bedrock for bounded language synthesis where needed.
6. Gate every sensitive read/write with authorization, approval, and audit.
7. Return typed response data and UI-card metadata.

## Target enterprise integrations
- SAP SuccessFactors: employee profile, leave, lifecycle and approved HR transactions.
- ServiceNow HRSD: HR case creation and case status.
- Payroll platform: payslip and payroll data through a dedicated least-privilege adapter.

Keep these behind interfaces. Do not allow an LLM to call enterprise APIs directly.

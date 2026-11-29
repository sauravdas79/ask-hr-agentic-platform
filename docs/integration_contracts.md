# Integration contracts (planned)

Define narrow interfaces before connecting enterprise systems:
- `EmployeeDirectory.get_employee(subject_id)`
- `LeaveService.get_balance(employee_context)` / `create_request(command)`
- `BenefitsService.get_applicable_plans(employee_context)`
- `PayrollService.get_payslip(employee_context, pay_period)`
- `HRCaseService.create_case(employee_context, category, description)`

Adapters must obtain credentials from managed identity/secret stores, enforce authorization server-side, use idempotency keys for writes, and return typed errors. Do not expose raw connector credentials or unrestricted query interfaces to agents.

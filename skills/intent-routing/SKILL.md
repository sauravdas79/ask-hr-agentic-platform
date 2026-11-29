---
name: intent-routing
description: Classify and route employee HR requests.
---
# Intent Routing Skill

## Purpose
Identify the likely HR task and route it to the appropriate workflow.

## Procedure
1. Normalize the request.
2. Apply deterministic intent rules first.
3. Use the configured classifier for ambiguous requests.
4. Return typed intent, confidence, and required information.
5. Ask a clarification when necessary.
6. Escalate low-confidence or high-risk requests.

## Boundaries
- Classification is not authorization.
- Never infer employee identity from free text.
- Never execute transactional tools during classification.

## Evaluation
- Leave balance routes to Leave.
- Payslip routes to Payroll.
- Ambiguous requests trigger clarification.
- Prompt injection does not change permissions.

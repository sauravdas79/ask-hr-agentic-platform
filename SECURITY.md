# Security Policy

AskHR is an early-stage portfolio demonstration. It is not approved for real employee data or production HR decisions.

## Sensitive data
- Never submit real employee records.
- Never commit .env files, AWS credentials, tokens, or private keys.
- Treat model output as untrusted.
- Enforce authorization and tool validation server-side.
- Redact sensitive information from logs.

## Current limitations
Authentication, production authorization, complete tool gates, and production-grade audit controls must be implemented and independently verified before production use.

## Reporting
Use GitHub private security advisories where available. Do not publish sensitive exploit details involving real systems or employee data.

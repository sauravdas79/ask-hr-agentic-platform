# Roadmap

## MVP foundation
- [x] FastAPI skeleton
- [x] Deterministic intent routing for a few demo intents
- [x] Bedrock Converse adapter seam
- [x] Synthetic employee and policy examples
- [x] Agent registry and initial pgvector schema
- [ ] Run install, tests, Docker and API smoke test locally

## Next
- Typed workflows for leave, payroll, benefits, HR case
- Real hybrid retrieval (BM25/full text + vector + RRF) with metadata applicability filters
- Authentication and employee-scoped authorization
- SuccessFactors and ServiceNow adapters
- UI card contract and progressive slot-filling
- Human approval and idempotent transaction execution
- Evaluation, red-team, latency and cost benchmarks

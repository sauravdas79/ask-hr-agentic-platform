# MCP and enterprise tool integration foundation

## Implemented in this repository

- `app/integrations/contracts.py`: provider-neutral employee directory,
  leave-service and HR-case contracts.
- `app/integrations/demo_adapters.py`: synthetic SAP-like reads and
  ServiceNow-like HR case operations.
- `app/mcp_servers/sap_server.py`: read-only employee profile and
  leave-balance MCP tools.
- `app/mcp_servers/servicenow_server.py`: mock HR case create/read MCP tools.
- `app/integrations/registry.py`: typed adapter registry for dependency
  injection as the application grows.

The official MCP Python SDK v2 provides the server implementation. MCP
standardizes tool discovery and invocation; it does not itself provide
employee authorization or make an external system secure.

## Run locally

Open separate PowerShell terminals from the repository root:

```powershell
python -m app.mcp_servers.sap_server
```

```powershell
python -m app.mcp_servers.servicenow_server
```

Both servers use stdio and synthetic in-memory data. Connect with an
MCP-compatible local client. Do not expose these demo servers on a network
or connect them to real HR records.

## Security boundary and remaining work

These are portfolio/demo MCP servers, not live SAP SuccessFactors or
ServiceNow HRSD connectors. The main FastAPI application still lacks
authenticated employee identity and record-level authorization. Therefore,
do not expose either server to untrusted clients, do not connect them to
production systems, and do not treat a model-supplied employee ID as proof
of identity.

Before live integration, implement and test:

1. OIDC/JWKS token validation and trusted subject-to-employee mapping.
2. Record-level authorization before every read and write.
3. Trusted actor context propagation from API/workflow into MCP tool calls.
4. Separate read and write scopes with least-privilege service identities.
5. Human confirmation and applicable approval for HR transactions.
6. Idempotency, typed errors, rate limits and audit correlation.
7. Secret management, TLS, monitoring and vendor-sandbox contract tests.

## Next milestones

1. Implement authentication and authorization in FastAPI.
2. Add real SAP SuccessFactors and ServiceNow adapters behind these
   contracts, using vendor-supported APIs and sandbox credentials.
3. Connect LangGraph to approved MCP tools through an MCP client.
4. Add approval workflows and end-to-end tests with vendor sandbox accounts.
5. Deploy protected MCP endpoints with operational monitoring.

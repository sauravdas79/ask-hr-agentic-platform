"""MCP server exposing synthetic ServiceNow HRSD-like case tools.

Case creation is a mock write operation, not a real ServiceNow API call.
"""

from mcp.server import MCPServer

from app.integrations.demo_adapters import DemoServiceNowAdapter

server = MCPServer("askhr-servicenow-demo")
adapter = DemoServiceNowAdapter()


@server.tool()
def create_hr_case(
    employee_id: str,
    category: str,
    description: str,
    confirmed: bool,
    idempotency_key: str,
) -> dict:
    """Create a synthetic HR case; requires explicit confirmation."""
    if not confirmed:
        return {"status": "confirmation_required"}
    if not employee_id.strip() or not category.strip():
        return {"status": "invalid_request"}
    try:
        case = adapter.create_case(
            employee_id=employee_id,
            category=category,
            description=description,
            idempotency_key=idempotency_key,
        )
    except ValueError as exc:
        return {"status": "invalid_request", "detail": str(exc)}
    return {"status": "created", **case}


@server.tool()
def get_hr_case(case_id: str) -> dict:
    """Read a synthetic HR case by its demo case ID."""
    case = adapter.get_case(case_id)
    if case is None:
        return {"status": "not_found"}
    return case


if __name__ == "__main__":
    server.run(transport="stdio")

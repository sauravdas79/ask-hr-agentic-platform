"""MCP server exposing read-only synthetic SAP-like HR tools.

Development demonstration only; it is not a SAP SuccessFactors connector.
"""

from mcp.server import MCPServer

from app.integrations.demo_adapters import DemoSAPAdapter

server = MCPServer("askhr-sap-demo")
adapter = DemoSAPAdapter()


@server.tool()
def get_employee_profile(employee_id: str) -> dict:
    """Read a synthetic employee profile from the local demo adapter."""
    employee = adapter.get_employee(employee_id)
    if employee is None:
        return {"status": "not_found"}
    return employee


@server.tool()
def get_leave_balance(employee_id: str) -> dict:
    """Read a synthetic annual leave balance from the local demo adapter."""
    balance = adapter.get_balance(employee_id)
    if balance is None:
        return {"status": "not_found"}
    return balance


if __name__ == "__main__":
    server.run(transport="stdio")

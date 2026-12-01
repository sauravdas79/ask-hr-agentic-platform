from app.integrations.demo_adapters import (
    DemoSAPAdapter,
    DemoServiceNowAdapter,
)


def test_demo_sap_adapter_returns_synthetic_employee_and_leave_balance():
    adapter = DemoSAPAdapter()

    employee = adapter.get_employee("E1001")
    balance = adapter.get_balance("E1001")

    assert employee is not None
    assert employee["data_classification"] == "synthetic_demo_data"
    assert balance == {
        "employee_id": "E1001",
        "annual_leave_balance_days": 18,
        "source": "synthetic_demo_data",
    }


def test_demo_sap_adapter_does_not_return_unknown_employee():
    adapter = DemoSAPAdapter()

    assert adapter.get_employee("UNKNOWN") is None
    assert adapter.get_balance("UNKNOWN") is None


def test_demo_servicenow_case_creation_is_idempotent():
    adapter = DemoServiceNowAdapter()

    first = adapter.create_case(
        "E1001", "benefits", "Question about plan", "request-001"
    )
    second = adapter.create_case(
        "E1001", "benefits", "Question about plan", "request-001"
    )

    assert first == second
    assert first["case_id"] == "DEMO-HR-00001"
    assert first["source"] == "synthetic_demo_data"


def test_demo_servicenow_case_can_be_retrieved():
    adapter = DemoServiceNowAdapter()
    created = adapter.create_case(
        "E1001", "payroll", "Payslip query", "request-002"
    )

    assert adapter.get_case(created["case_id"]) == created
    assert adapter.get_case("missing") is None

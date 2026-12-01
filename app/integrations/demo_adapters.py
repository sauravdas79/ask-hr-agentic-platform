"""Synthetic-data adapters for local development and automated tests.

These are not SAP SuccessFactors or ServiceNow connectors.
"""

from app.data.employee_demo import EMPLOYEES


class DemoSAPAdapter:
    """In-memory stand-in for narrow SAP SuccessFactors read operations."""

    def get_employee(self, employee_id: str) -> dict | None:
        employee = EMPLOYEES.get(employee_id)
        return dict(employee) if employee else None

    def get_balance(self, employee_id: str) -> dict | None:
        employee = EMPLOYEES.get(employee_id)
        if not employee:
            return None
        return {
            "employee_id": employee_id,
            "annual_leave_balance_days": employee[
                "annual_leave_balance_days"
            ],
            "source": "synthetic_demo_data",
        }


class DemoServiceNowAdapter:
    """In-memory stand-in for ServiceNow HRSD case operations."""

    def __init__(self) -> None:
        self._cases: dict[str, dict] = {}
        self._idempotency: dict[str, str] = {}
        self._next_id = 1

    def create_case(
        self,
        employee_id: str,
        category: str,
        description: str,
        idempotency_key: str,
    ) -> dict:
        if not idempotency_key.strip():
            raise ValueError("An idempotency key is required.")

        existing_id = self._idempotency.get(idempotency_key)
        if existing_id:
            return dict(self._cases[existing_id])

        case_id = f"DEMO-HR-{self._next_id:05d}"
        self._next_id += 1
        case = {
            "case_id": case_id,
            "employee_id": employee_id,
            "category": category,
            "description": description,
            "state": "new",
            "source": "synthetic_demo_data",
        }
        self._cases[case_id] = case
        self._idempotency[idempotency_key] = case_id
        return dict(case)

    def get_case(self, case_id: str) -> dict | None:
        case = self._cases.get(case_id)
        return dict(case) if case else None

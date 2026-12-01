"""Provider-neutral contracts for HR system integrations.

Implementations must enforce authorization before accessing real employee
records or creating transactions.
"""

from typing import Protocol


class EmployeeDirectory(Protocol):
    def get_employee(self, employee_id: str) -> dict | None: ...


class LeaveService(Protocol):
    def get_balance(self, employee_id: str) -> dict | None: ...


class HRCaseService(Protocol):
    def create_case(
        self,
        employee_id: str,
        category: str,
        description: str,
        idempotency_key: str,
    ) -> dict: ...

    def get_case(self, case_id: str) -> dict | None: ...

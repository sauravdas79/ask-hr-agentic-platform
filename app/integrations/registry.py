"""Explicit registry for approved integration adapters."""

from dataclasses import dataclass

from app.integrations.contracts import (
    EmployeeDirectory,
    HRCaseService,
    LeaveService,
)


@dataclass(frozen=True)
class IntegrationRegistry:
    employee_directory: EmployeeDirectory
    leave_service: LeaveService
    hr_case_service: HRCaseService

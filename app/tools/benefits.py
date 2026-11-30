"""LangChain tools for Benefits operations."""

import json

from langchain_core.tools import tool

from app.domains.benefits import assess_benefits


@tool
def benefits_assessment(employee_id: str, question: str) -> str:
    """Assess a synthetic employee's benefits question using available
    employee context and the current demo policy evidence.

    Returns a JSON-encoded assessment. It does not independently
    establish legal or contractual eligibility.
    """
    result = assess_benefits(
        employee_id=employee_id,
        question=question,
    )
    return json.dumps(result, ensure_ascii=False)

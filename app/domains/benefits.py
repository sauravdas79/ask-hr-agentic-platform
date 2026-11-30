"""Evidence-based Benefits domain operations."""

from pathlib import Path

from app.data.employee_demo import EMPLOYEES

POLICY_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "policies"
    / "benefits_policy.md"
)

REQUIRED_CONTEXT = [
    "country",
    "employing_entity",
    "employment_category",
    "effective_date",
    "applicable_benefits_plan",
]


def assess_benefits(
    employee_id: str,
    question: str,
) -> dict:
    """Assess whether available evidence supports a benefits decision.

    This MVP deliberately abstains when authoritative eligibility
    rules or trusted employee context are unavailable.
    """
    employee = EMPLOYEES.get(employee_id)

    if not employee:
        return {
            "status": "employee_not_found",
            "requires_human_review": True,
            "answer": (
                "I couldn't locate the synthetic demo employee record. "
                "Please contact HR for assistance."
            ),
            "evidence": [],
            "missing_context": REQUIRED_CONTEXT,
        }

    policy_text = POLICY_PATH.read_text(encoding="utf-8")

    missing_context = [
        field
        for field in REQUIRED_CONTEXT
        if not employee.get(field)
    ]

    return {
        "status": "human_review_required",
        "requires_human_review": True,
        "answer": (
            "I cannot confirm your benefits or parental leave eligibility "
            "from the available information. Benefits depend on country, "
            "employing entity, employment category, effective date and "
            "the applicable plan. The current demo policy does not define "
            "eligibility rules. Please ask HR to verify your applicable plan."
        ),
        "employee_id": employee_id,
        "question": question,
        "missing_context": missing_context,
        "evidence": [
            {
                "source": POLICY_PATH.name,
                "content": policy_text.strip(),
                "classification": "synthetic_demo_policy",
            }
        ],
    }

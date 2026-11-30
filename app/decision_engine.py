from dataclasses import dataclass


@dataclass(frozen=True)
class Decision:
    intent: str
    confidence: float
    route: str
    requires_llm: bool = False


_RULES = {
    "leave_balance": (
        "leave balance",
        "how many days off",
        "remaining leave",
    ),
    "leave_request": (
        "request leave",
        "apply for leave",
        "take leave",
    ),
    "payslip": (
        "payslip",
        "salary slip",
        "pay slip",
    ),
    "benefits": (
        "benefits",
        "health insurance",
        "medical insurance",
        "parental leave",
        "maternity leave",
        "paternity leave",
        "parental benefits",
        "maternity benefits",
        "paternity benefits",
    ),
    "employee_profile": (
        "my profile",
        "my designation",
        "my manager",
    ),
    "hr_case": (
        "hr case",
        "raise a ticket",
        "contact hr",
    ),
}


def classify_intent(message: str) -> Decision:
    text = message.casefold().strip()

    for intent, phrases in _RULES.items():
        if any(phrase in text for phrase in phrases):
            route = (
                "benefits_specialist"
                if intent == "benefits"
                else "deterministic"
            )
            return Decision(intent, 0.96, route)

    return Decision(
        "general_hr_question",
        0.35,
        "supervisor",
        True,
    )

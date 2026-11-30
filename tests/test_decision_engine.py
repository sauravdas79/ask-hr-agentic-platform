from app.decision_engine import classify_intent


def test_leave_balance_routes_deterministically():
    result = classify_intent("What is my leave balance?")
    assert result.intent == "leave_balance"
    assert result.route == "deterministic"
    assert result.requires_llm is False

def test_unknown_question_goes_to_supervisor():
    result = classify_intent("Explain the policy for my situation")
    assert result.route == "supervisor"
    assert result.requires_llm is True

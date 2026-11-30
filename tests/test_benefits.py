import json

from app.decision_engine import classify_intent
from app.domains.benefits import assess_benefits
from app.graph import hr_graph, skill_registry
from app.tools.benefits import benefits_assessment


def test_parental_leave_routes_to_benefits():
    result = classify_intent(
        "Am I eligible for parental leave in India?"
    )

    assert result.intent == "benefits"
    assert result.route == "benefits_specialist"


def test_benefits_service_does_not_invent_eligibility():
    result = assess_benefits(
        "E1001",
        "Am I eligible for parental leave in India?",
    )

    assert result["status"] == "human_review_required"
    assert result["requires_human_review"] is True
    assert result["missing_context"]
    assert result["evidence"]


def test_benefits_tool_invokes_domain_service():
    raw_result = benefits_assessment.invoke(
        {
            "employee_id": "E1001",
            "question": "Am I eligible for parental leave in India?",
        }
    )

    result = json.loads(raw_result)

    assert result["status"] == "human_review_required"
    assert result["requires_human_review"] is True


def test_benefits_graph_uses_registered_skills():
    assert skill_registry.get("benefits")
    assert skill_registry.get("hr-policy-retrieval")

    result = hr_graph.invoke(
        {
            "message": "Am I eligible for parental leave in India?",
            "employee_id": "E1001",
        }
    )

    assert result["requires_human_review"] is True
    assert result["data"]["status"] == "human_review_required"
    assert "cannot confirm" in result["answer"].lower()


def test_unknown_employee_does_not_receive_another_profile():
    result = assess_benefits(
        "UNKNOWN",
        "Am I eligible for parental leave?",
    )

    assert result["status"] == "employee_not_found"
    assert result["requires_human_review"] is True
    assert "Alex Morgan" not in result["answer"]

"""AskHR LangGraph workflow."""

import json
from typing import TypedDict

from langgraph.graph import END, StateGraph

from app.agents import answer_policy_question
from app.decision_engine import classify_intent
from app.skills.registry import SkillRegistry
from app.tools.benefits import benefits_assessment


class HRState(TypedDict, total=False):
    message: str
    employee_id: str
    intent: str
    answer: str
    data: dict
    requires_human_review: bool


# Load and validate skills when the application module is initialized.
skill_registry = SkillRegistry()
skill_registry.load_all()


def _benefits_specialist(state: HRState) -> dict:
    """Execute the Benefits workflow using its registered skills and tool."""

    benefits_skill = skill_registry.get("benefits")
    retrieval_skill = skill_registry.get("hr-policy-retrieval")

    # These instructions provide workflow context; they are not executable code.
    if not benefits_skill.instructions or not retrieval_skill.instructions:
        raise RuntimeError("Required Benefits skills are unavailable.")

    raw_result = benefits_assessment.invoke(
        {
            "employee_id": state.get("employee_id", "E1001"),
            "question": state["message"],
        }
    )

    result = json.loads(raw_result)

    return {
        "answer": result["answer"],
        "data": result,
        "requires_human_review": result["requires_human_review"],
    }


def _supervisor(state: HRState) -> dict:
    return {
        "answer": answer_policy_question(state["message"]),
        "requires_human_review": False,
        "data": {},
    }


def _select_workflow(state: HRState) -> str:
    decision = classify_intent(state["message"])

    if decision.intent == "benefits":
        return "benefits"

    return "supervisor"


_builder = StateGraph(HRState)

_builder.add_node("benefits", _benefits_specialist)
_builder.add_node("supervisor", _supervisor)

_builder.set_conditional_entry_point(
    _select_workflow,
    {
        "benefits": "benefits",
        "supervisor": "supervisor",
    },
)

_builder.add_edge("benefits", END)
_builder.add_edge("supervisor", END)

hr_graph = _builder.compile()

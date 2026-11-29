from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.agents import answer_policy_question

class HRState(TypedDict):
    message: str
    answer: str

def _supervisor(state: HRState) -> HRState:
    return {"message": state["message"], "answer": answer_policy_question(state["message"])}

_builder = StateGraph(HRState)
_builder.add_node("supervisor", _supervisor)
_builder.set_entry_point("supervisor")
_builder.add_edge("supervisor", END)
hr_graph = _builder.compile()

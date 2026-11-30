from fastapi import FastAPI

from app.audit import record_event
from app.data.employee_demo import EMPLOYEES
from app.decision_engine import classify_intent
from app.graph import hr_graph
from app.schemas import ChatRequest, ChatResponse

app = FastAPI(
    title="AskHR - Agentic HR Assistant Platform",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    employee_id = request.employee_id or "E1001"
    decision = classify_intent(request.message)

    data = {}
    answer = ""
    requires_human_review = False

    if decision.intent == "leave_balance":
        employee = EMPLOYEES.get(employee_id)

        data = (
            {
                "annual_leave_balance_days":
                    employee["annual_leave_balance_days"]
            }
            if employee
            else {}
        )

        answer = (
            f"You have {data['annual_leave_balance_days']} "
            "annual leave days remaining."
            if data
            else "I couldn't locate the demo employee record."
        )

    elif decision.intent == "payslip":
        answer = (
            "Payslip access is mocked in this MVP. "
            "A production implementation must verify identity "
            "and payroll entitlement before retrieving a document."
        )

    elif decision.intent == "leave_request":
        answer = (
            "I can help prepare a leave request. Date validation, "
            "balance checks, manager approval, and SuccessFactors "
            "submission are not implemented yet."
        )

    elif decision.intent == "employee_profile":
        employee = EMPLOYEES.get(employee_id)
        data = employee or {}

        answer = (
            f"Your demo profile is {employee['name']}, "
            f"{employee['title']}."
            if employee
            else "I couldn't locate the demo employee record."
        )

    elif decision.intent == "hr_case":
        answer = (
            "HR case creation is not connected. In production this "
            "would create a ServiceNow HRSD case after authorization "
            "and confirmation."
        )

    else:
        result = hr_graph.invoke(
            {
                "message": request.message,
                "employee_id": employee_id,
                "intent": decision.intent,
            }
        )

        answer = result["answer"]
        data = result.get("data", {})
        requires_human_review = result.get(
            "requires_human_review",
            False,
        )

    record_event(
        "chat_request",
        employee_id,
        {
            "intent": decision.intent,
            "route": decision.route,
            "requires_human_review": requires_human_review,
        },
    )

    return ChatResponse(
        intent=decision.intent,
        route=decision.route,
        answer=answer,
        data=data,
        requires_human_review=requires_human_review,
    )

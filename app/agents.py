from app.retrieval import retrieve_policy_snippets
from app.bedrock import generate_answer, BedrockUnavailable

AGENT_REGISTRY = {
    "employee_profile": "Employee Profile Agent",
    "benefits": "Benefits Agent",
    "leave": "Leave Agent",
    "payroll": "Payroll Agent",
    "employee_lifecycle": "Employee Lifecycle Agent",
    "hr_compliance": "HR Compliance Agent",
    "employee_relations": "Employee Relations Agent",
    "workforce_planning": "Workforce Planning Agent",
}

def answer_policy_question(question: str) -> str:
    snippets = retrieve_policy_snippets(question)
    if not snippets:
        return "I couldn't find an applicable policy excerpt. Please contact HR or provide your country/entity and employment context."
    context = "\n---\n".join(snippets)
    prompt = (
        "Answer the employee's HR question using only the policy excerpts below. "
        "If the excerpts do not answer it, say so. Do not invent eligibility or approvals.\n\n"
        f"POLICY EXCERPTS:\n{context}\n\nQUESTION: {question}"
    )
    try:
        return generate_answer(prompt)
    except BedrockUnavailable:
        return "I found potentially relevant policy text, but Bedrock is not configured. Please review the retrieved policy with HR."

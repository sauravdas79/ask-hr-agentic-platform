from typing import Any

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)
    employee_id: str | None = None
    session_id: str | None = None

class ChatResponse(BaseModel):
    intent: str
    route: str
    answer: str
    data: dict[str, Any] = {}
    requires_human_review: bool = False

from typing import List, Optional

from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1, description="Source code to review")
    language: str = Field(default="python", description="Programming language")
    filename: Optional[str] = Field(default=None, description="Optional file name")
    use_llm: bool = Field(
        default=False, description="Enable external LLM provider if configured"
    )


class ReviewIssue(BaseModel):
    severity: str
    category: str
    message: str
    suggestion: str
    line_hint: Optional[int] = None


class ReviewResponse(BaseModel):
    score: int = Field(..., ge=0, le=100)
    summary: str
    issues: List[ReviewIssue]
    improvements: List[str]
    model_used: str


class ReviewHistoryItem(BaseModel):
    id: int
    language: str
    filename: Optional[str] = None
    score: int
    summary: str
    model_used: str
    created_at: str

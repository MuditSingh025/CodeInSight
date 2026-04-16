from typing import List

from backend.models import ReviewIssue, ReviewResponse
from backend.providers import LLMProviderError, review_with_openai


def _static_issues(code: str) -> List[ReviewIssue]:
    issues: List[ReviewIssue] = []
    lines = code.splitlines()

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if "print(" in stripped:
            issues.append(
                ReviewIssue(
                    severity="low",
                    category="maintainability",
                    message="Debug print statement found.",
                    suggestion="Replace with structured logging.",
                    line_hint=idx,
                )
            )
        if len(line) > 100:
            issues.append(
                ReviewIssue(
                    severity="low",
                    category="style",
                    message="Line exceeds 100 characters.",
                    suggestion="Wrap the line to improve readability.",
                    line_hint=idx,
                )
            )
        if "except Exception" in stripped:
            issues.append(
                ReviewIssue(
                    severity="high",
                    category="reliability",
                    message="Broad exception catch may hide real failures.",
                    suggestion="Catch specific exception classes.",
                    line_hint=idx,
                )
            )
        if "password =" in stripped.lower():
            issues.append(
                ReviewIssue(
                    severity="high",
                    category="security",
                    message="Potential hardcoded secret detected.",
                    suggestion="Use environment variables or secret manager.",
                    line_hint=idx,
                )
            )

    if "TODO" in code:
        issues.append(
            ReviewIssue(
                severity="medium",
                category="code_health",
                message="Unresolved TODO found.",
                suggestion="Create a tracked issue or complete implementation.",
            )
        )
    return issues


def _score(issues: List[ReviewIssue]) -> int:
    score = 100
    for issue in issues:
        if issue.severity == "high":
            score -= 15
        elif issue.severity == "medium":
            score -= 8
        else:
            score -= 3
    return max(score, 0)


async def run_review(code: str, language: str, use_llm: bool) -> ReviewResponse:
    issues = _static_issues(code)
    model_used = "rule-engine-v1"

    if use_llm:
        try:
            llm_issues = await review_with_openai(code=code, language=language)
            if llm_issues:
                issues.extend(llm_issues)
                model_used = "rule-engine-v1 + openai:gpt-4o-mini"
        except LLMProviderError:
            model_used = "rule-engine-v1 (llm_unavailable)"

    score = _score(issues)
    summary = (
        "Code appears production-ready with minor improvements."
        if score >= 85
        else "Code has notable quality or reliability issues."
    )
    improvements = [
        "Add unit tests for critical paths.",
        "Replace weak error handling with specific exceptions.",
        "Adopt consistent logging and formatting rules.",
    ]
    return ReviewResponse(
        score=score,
        summary=summary,
        issues=issues[:10],
        improvements=improvements,
        model_used=model_used,
    )

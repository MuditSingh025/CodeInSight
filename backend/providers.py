import os
from typing import List

import httpx

from backend.models import ReviewIssue


class LLMProviderError(RuntimeError):
    pass


async def review_with_openai(code: str, language: str) -> List[ReviewIssue]:
    """
    Calls OpenAI Chat Completions API when OPENAI_API_KEY is available.
    Keeps the response contract strict and simple.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise LLMProviderError("OPENAI_API_KEY not configured.")

    prompt = (
        "You are a senior code reviewer. Return concise findings only.\n"
        "Output exactly 3 issues in this format per line:\n"
        "severity|category|message|suggestion|line\n"
        f"Language: {language}\n"
        "Code:\n"
        f"{code}"
    )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=payload,
        )
    if response.status_code >= 300:
        raise LLMProviderError(f"OpenAI error: {response.text}")

    content = response.json()["choices"][0]["message"]["content"]
    issues: List[ReviewIssue] = []
    for row in content.splitlines():
        parts = [p.strip() for p in row.split("|")]
        if len(parts) != 5:
            continue
        line_hint = int(parts[4]) if parts[4].isdigit() else None
        issues.append(
            ReviewIssue(
                severity=parts[0] or "medium",
                category=parts[1] or "general",
                message=parts[2],
                suggestion=parts[3],
                line_hint=line_hint,
            )
        )
    return issues

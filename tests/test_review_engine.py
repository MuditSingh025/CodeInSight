import pytest

from backend.review_engine import run_review


@pytest.mark.asyncio
async def test_static_review_detects_security_issue():
    code = 'password = "plaintext"\nprint("hello")'
    result = await run_review(code=code, language="python", use_llm=False)
    categories = {issue.category for issue in result.issues}
    assert "security" in categories
    assert result.score < 100

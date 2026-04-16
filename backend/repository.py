import json
from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.entities import ReviewRun
from backend.models import ReviewHistoryItem, ReviewRequest, ReviewResponse


def save_review(db: Session, payload: ReviewRequest, result: ReviewResponse) -> ReviewRun:
    row = ReviewRun(
        language=payload.language,
        filename=payload.filename,
        code=payload.code,
        score=result.score,
        summary=result.summary,
        model_used=result.model_used,
        issues_json=json.dumps([issue.model_dump() for issue in result.issues]),
        improvements_json=json.dumps(result.improvements),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def list_reviews(db: Session, limit: int = 20) -> List[ReviewHistoryItem]:
    stmt = select(ReviewRun).order_by(ReviewRun.created_at.desc()).limit(limit)
    rows = db.execute(stmt).scalars().all()
    return [
        ReviewHistoryItem(
            id=row.id,
            language=row.language,
            filename=row.filename,
            score=row.score,
            summary=row.summary,
            model_used=row.model_used,
            created_at=row.created_at.isoformat(),
        )
        for row in rows
    ]

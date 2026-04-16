from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from backend.db import SessionLocal
from backend.models import ReviewHistoryItem, ReviewRequest, ReviewResponse
from backend.repository import list_reviews, save_review
from backend.review_engine import run_review

app = FastAPI(title="CodeInSight API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/review", response_model=ReviewResponse)
async def review(
    payload: ReviewRequest, db: Session = Depends(get_db)
) -> ReviewResponse:
    result = await run_review(
        code=payload.code, language=payload.language, use_llm=payload.use_llm
    )
    save_review(db=db, payload=payload, result=result)
    return result


@app.get("/reviews", response_model=list[ReviewHistoryItem])
async def reviews(limit: int = 20, db: Session = Depends(get_db)) -> list[ReviewHistoryItem]:
    return list_reviews(db=db, limit=limit)

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.security import get_current_user, get_db
from models.user import User
from schemas.progress import (
    LearnedWordResponse,
    LearningStateResponse,
    LearningStateUpdate,
    QuickReviewAnswer,
    QuickReviewAnswerResponse,
    QuickReviewSessionResponse,
    TopicProgressResponse,
    LearningStreakResponse,
)
from services.progress_service import (
    create_quick_review,
    get_topic_progress,
    mark_word_learned,
    submit_quick_review_answer,
    get_learning_streak,
    get_learning_state,
    save_learning_state,
)


router = APIRouter(tags=["Learning progress"])


@router.get("/progress/streak", response_model=LearningStreakResponse)
def read_learning_streak(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return get_learning_streak(db, user)


@router.get("/progress/state", response_model=LearningStateResponse)
def read_learning_state(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return get_learning_state(db, user)


@router.put("/progress/state", response_model=LearningStateResponse)
def update_learning_state(
    data: LearningStateUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return save_learning_state(db, user, data.data)


@router.get(
    "/topics/{topic_id}/progress",
    response_model=TopicProgressResponse,
)
def read_topic_progress(
    topic_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return get_topic_progress(db, user, topic_id)


@router.post(
    "/topics/{topic_id}/words/{word_id}/learn",
    response_model=LearnedWordResponse,
)
def learn_topic_word(
    topic_id: int,
    word_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return mark_word_learned(db, user, topic_id, word_id)


@router.post(
    "/topics/{topic_id}/quick-review",
    response_model=QuickReviewSessionResponse,
)
def start_quick_review(
    topic_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return create_quick_review(db, user, topic_id)


@router.post(
    "/review-sessions/{review_session_id}/items/{item_id}/answer",
    response_model=QuickReviewAnswerResponse,
)
def answer_quick_review_item(
    review_session_id: int,
    item_id: int,
    data: QuickReviewAnswer,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return submit_quick_review_answer(
        db,
        user,
        review_session_id,
        item_id,
        data.answer,
    )
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.challenge import ChallengeRead, LeaderboardEntry, ProgressRequest
from app.services.challenge_service import ChallengeService

router = APIRouter(prefix="/challenges", tags=["Défis"])


@router.get("", response_model=list[ChallengeRead])
def list_challenges(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[ChallengeRead]:
    return ChallengeService(db).list_challenges(user.id)


@router.get("/today", response_model=ChallengeRead | None)
def today_challenge(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> ChallengeRead | None:
    return ChallengeService(db).today(user.id)


@router.get("/leaderboard", response_model=list[LeaderboardEntry])
def leaderboard(limit: int = 10, db: Session = Depends(get_db)) -> list[LeaderboardEntry]:
    return ChallengeService(db).leaderboard(min(max(limit, 1), 50))


@router.get("/me", response_model=list[dict])
def my_history(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[dict]:
    return ChallengeService(db).my_history(user.id)


@router.get("/{challenge_id}", response_model=ChallengeRead)
def get_challenge(
    challenge_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ChallengeRead:
    return ChallengeService(db).get_challenge(challenge_id, user.id)


@router.post("/{challenge_id}/join", response_model=ChallengeRead, status_code=201)
def join_challenge(
    challenge_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ChallengeRead:
    return ChallengeService(db).join(challenge_id, user.id)


@router.post("/{challenge_id}/progress", response_model=ChallengeRead)
def update_progress(
    challenge_id: int,
    payload: ProgressRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ChallengeRead:
    return ChallengeService(db).update_progress(challenge_id, user.id, payload.value)

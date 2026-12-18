from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.challenge import Difficulty, ParticipationStatus
from app.schemas.user import ORMModel


class ChallengeRead(ORMModel):
    id: int
    title: str
    description: str
    exercise_description: str
    target_value: int
    unit: str
    xp_reward: int
    badge: str
    difficulty: Difficulty
    challenge_date: date
    mascot_hint: str
    participation_status: ParticipationStatus | None = None
    progress_value: int = 0


class ProgressRequest(BaseModel):
    value: int = Field(ge=0, le=100000)


class ParticipationRead(ORMModel):
    id: int
    challenge_id: int
    status: ParticipationStatus
    progress_value: int
    xp_awarded: int
    completed_at: datetime | None
    challenge: ChallengeRead


class LeaderboardEntry(BaseModel):
    rank: int
    username: str
    full_name: str
    xp: int
    level: int
    badges: int

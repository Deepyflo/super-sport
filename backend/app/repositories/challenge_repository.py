from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.challenge import Challenge, ChallengeParticipation, ParticipationStatus
from app.repositories.base import BaseRepository


class ChallengeRepository(BaseRepository[Challenge]):
    model = Challenge

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_by_date(self, day: date) -> Challenge | None:
        return self.db.scalar(select(Challenge).where(Challenge.challenge_date == day))

    def latest_before(self, day: date) -> Challenge | None:
        stmt = (
            select(Challenge)
            .where(Challenge.challenge_date <= day)
            .order_by(Challenge.challenge_date.desc())
            .limit(1)
        )
        return self.db.scalar(stmt)

    def list_all(self) -> list[Challenge]:
        return list(self.db.scalars(select(Challenge).order_by(Challenge.challenge_date.desc())).all())


class ParticipationRepository(BaseRepository[ChallengeParticipation]):
    model = ChallengeParticipation

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_for_user(self, user_id: int, challenge_id: int) -> ChallengeParticipation | None:
        stmt = select(ChallengeParticipation).where(
            ChallengeParticipation.user_id == user_id,
            ChallengeParticipation.challenge_id == challenge_id,
        )
        return self.db.scalar(stmt)

    def list_for_user(self, user_id: int) -> list[ChallengeParticipation]:
        stmt = (
            select(ChallengeParticipation)
            .where(ChallengeParticipation.user_id == user_id)
            .order_by(ChallengeParticipation.id.desc())
        )
        return list(self.db.scalars(stmt).unique().all())

    def count_completed(self, user_id: int) -> int:
        stmt = select(ChallengeParticipation).where(
            ChallengeParticipation.user_id == user_id,
            ChallengeParticipation.status == ParticipationStatus.COMPLETED,
        )
        return len(list(self.db.scalars(stmt).all()))

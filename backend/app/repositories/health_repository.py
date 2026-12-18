from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.health import Goal, Measurement
from app.repositories.base import BaseRepository


class MeasurementRepository(BaseRepository[Measurement]):
    model = Measurement

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_for_user(self, user_id: int, limit: int = 100) -> list[Measurement]:
        stmt = (
            select(Measurement)
            .where(Measurement.user_id == user_id)
            .order_by(Measurement.measured_at.desc())
            .limit(limit)
        )
        return list(self.db.scalars(stmt).all())

    def latest_for_user(self, user_id: int) -> Measurement | None:
        stmt = (
            select(Measurement)
            .where(Measurement.user_id == user_id)
            .order_by(Measurement.measured_at.desc())
            .limit(1)
        )
        return self.db.scalar(stmt)


class GoalRepository(BaseRepository[Goal]):
    model = Goal

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_for_user(self, user_id: int) -> list[Goal]:
        return list(self.db.scalars(select(Goal).where(Goal.user_id == user_id).order_by(Goal.id.desc())).all())

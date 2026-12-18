from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.gym import Gym
from app.repositories.base import BaseRepository


class GymRepository(BaseRepository[Gym]):
    model = Gym

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list(self) -> list[Gym]:
        return list(self.db.scalars(select(Gym).order_by(Gym.id)).all())

    def get_by_slug(self, slug: str) -> Gym | None:
        return self.db.scalar(select(Gym).where(Gym.slug == slug))

    def coaches(self, gym_id: int) -> list:
        from app.models.live_class import LiveClass

        stmt = select(LiveClass).where(LiveClass.gym_id == gym_id).order_by(LiveClass.start_at)
        return list(self.db.scalars(stmt).all())

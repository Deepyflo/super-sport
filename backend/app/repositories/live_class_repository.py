from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.live_class import Booking, BookingStatus, LiveClass
from app.repositories.base import BaseRepository


class LiveClassRepository(BaseRepository[LiveClass]):
    model = LiveClass

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list(
        self,
        class_type: str | None = None,
        online: bool | None = None,
        gym_id: int | None = None,
        upcoming_only: bool = True,
    ) -> list[LiveClass]:
        stmt = select(LiveClass).order_by(LiveClass.start_at)
        if upcoming_only:
            stmt = stmt.where(LiveClass.start_at >= datetime.now(UTC))
        if class_type:
            stmt = stmt.where(LiveClass.class_type == class_type)
        if online is not None:
            stmt = stmt.where(LiveClass.is_online.is_(online))
        if gym_id is not None:
            stmt = stmt.where(LiveClass.gym_id == gym_id)
        return list(self.db.scalars(stmt).unique().all())

    def count_confirmed(self, live_class_id: int) -> int:
        stmt = select(func.count(Booking.id)).where(
            Booking.live_class_id == live_class_id, Booking.status == BookingStatus.CONFIRMED
        )
        return int(self.db.scalar(stmt) or 0)


class BookingRepository(BaseRepository[Booking]):
    model = Booking

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_for_user_class(self, user_id: int, live_class_id: int) -> Booking | None:
        stmt = select(Booking).where(Booking.user_id == user_id, Booking.live_class_id == live_class_id)
        return self.db.scalar(stmt)

    def list_for_user(self, user_id: int) -> list[Booking]:
        stmt = select(Booking).where(Booking.user_id == user_id).order_by(Booking.id.desc())
        return list(self.db.scalars(stmt).unique().all())

    def count_confirmed_between(self, user_id: int, start: datetime, end: datetime) -> int:
        stmt = (
            select(func.count(Booking.id))
            .join(LiveClass, Booking.live_class_id == LiveClass.id)
            .where(
                Booking.user_id == user_id,
                Booking.status == BookingStatus.CONFIRMED,
                LiveClass.start_at >= start,
                LiveClass.start_at < end,
            )
        )
        return int(self.db.scalar(stmt) or 0)

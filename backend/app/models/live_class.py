import enum
from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Enum as SAEnum, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class ClassType(str, enum.Enum):
    HIIT = "HIIT"
    YOGA = "YOGA"
    PILATES = "PILATES"
    CARDIO = "CARDIO"
    STRENGTH = "STRENGTH"
    ABS_GLUTES = "ABS_GLUTES"
    ZUMBA = "ZUMBA"
    CROSSFIT = "CROSSFIT"


class BookingStatus(str, enum.Enum):
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"
    ATTENDED = "ATTENDED"


class LiveClass(Base):
    __tablename__ = "live_classes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150))
    class_type: Mapped[ClassType] = mapped_column(SAEnum(ClassType, native_enum=False, length=20))
    coach_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    gym_id: Mapped[int | None] = mapped_column(ForeignKey("gyms.id", ondelete="SET NULL"), nullable=True)
    is_online: Mapped[bool] = mapped_column(Boolean, default=False)
    start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    duration_min: Mapped[int] = mapped_column(Integer, default=45)
    capacity: Mapped[int] = mapped_column(Integer, default=20)
    room: Mapped[str] = mapped_column(String(80), default="")
    description: Mapped[str] = mapped_column(Text, default="")
    stream_url: Mapped[str | None] = mapped_column(String(255), nullable=True)

    coach: Mapped["User"] = relationship(lazy="joined", foreign_keys=[coach_id])
    gym: Mapped["Gym"] = relationship(lazy="joined")


class Booking(Base):
    __tablename__ = "bookings"
    __table_args__ = (UniqueConstraint("user_id", "live_class_id", name="uq_booking_user_class"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    live_class_id: Mapped[int] = mapped_column(ForeignKey("live_classes.id", ondelete="CASCADE"), index=True)
    status: Mapped[BookingStatus] = mapped_column(
        SAEnum(BookingStatus, native_enum=False, length=20), default=BookingStatus.CONFIRMED
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    live_class: Mapped[LiveClass] = relationship(lazy="joined")


from app.models.gym import Gym  # noqa: E402
from app.models.user import User  # noqa: E402

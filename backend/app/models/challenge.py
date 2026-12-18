import enum
from datetime import UTC, date, datetime

from sqlalchemy import Date, DateTime, Enum as SAEnum, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Difficulty(str, enum.Enum):
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


class ParticipationStatus(str, enum.Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"


class Challenge(Base):
    __tablename__ = "challenges"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(Text, default="")
    exercise_description: Mapped[str] = mapped_column(Text, default="")
    target_value: Mapped[int] = mapped_column(Integer)
    unit: Mapped[str] = mapped_column(String(30), default="reps")
    xp_reward: Mapped[int] = mapped_column(Integer, default=50)
    badge: Mapped[str] = mapped_column(String(80), default="")
    difficulty: Mapped[Difficulty] = mapped_column(
        SAEnum(Difficulty, native_enum=False, length=20), default=Difficulty.EASY
    )
    challenge_date: Mapped[date] = mapped_column(Date, unique=True, index=True)
    mascot_hint: Mapped[str] = mapped_column(String(255), default="")


class ChallengeParticipation(Base):
    __tablename__ = "challenge_participations"
    __table_args__ = (UniqueConstraint("user_id", "challenge_id", name="uq_participation_user_challenge"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    challenge_id: Mapped[int] = mapped_column(ForeignKey("challenges.id", ondelete="CASCADE"), index=True)
    status: Mapped[ParticipationStatus] = mapped_column(
        SAEnum(ParticipationStatus, native_enum=False, length=20), default=ParticipationStatus.IN_PROGRESS
    )
    progress_value: Mapped[int] = mapped_column(Integer, default=0)
    xp_awarded: Mapped[int] = mapped_column(Integer, default=0)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))

    challenge: Mapped[Challenge] = relationship(lazy="joined")

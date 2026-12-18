import enum

from sqlalchemy import Boolean, Enum as SAEnum, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class ProgramLevel(str, enum.Enum):
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


class SessionType(str, enum.Enum):
    STRENGTH = "STRENGTH"
    CARDIO = "CARDIO"
    YOGA = "YOGA"
    PILATES = "PILATES"
    GYMNASTICS = "GYMNASTICS"
    BODYWEIGHT = "BODYWEIGHT"
    BIKE = "BIKE"


class Program(Base):
    __tablename__ = "programs"

    id: Mapped[int] = mapped_column(primary_key=True)
    coach_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title: Mapped[str] = mapped_column(String(150))
    slug: Mapped[str] = mapped_column(String(150), unique=True, index=True)
    description: Mapped[str] = mapped_column(Text, default="")
    level: Mapped[ProgramLevel] = mapped_column(SAEnum(ProgramLevel, native_enum=False, length=20))
    session_type: Mapped[SessionType] = mapped_column(SAEnum(SessionType, native_enum=False, length=20))
    duration_min: Mapped[int] = mapped_column(Integer, default=30)
    objective: Mapped[str] = mapped_column(String(255), default="")
    progression: Mapped[str] = mapped_column(Text, default="")
    video_url: Mapped[str | None] = mapped_column(String(255), nullable=True)
    images: Mapped[list] = mapped_column(JSON, default=list)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    exercises: Mapped[list["Exercise"]] = relationship(
        back_populates="program", cascade="all, delete-orphan", order_by="Exercise.position"
    )


class Exercise(Base):
    __tablename__ = "exercises"

    id: Mapped[int] = mapped_column(primary_key=True)
    program_id: Mapped[int] = mapped_column(ForeignKey("programs.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text, default="")
    sets: Mapped[int] = mapped_column(Integer, default=3)
    reps: Mapped[str] = mapped_column(String(30), default="12")
    duration_sec: Mapped[int | None] = mapped_column(Integer, nullable=True)
    rest_sec: Mapped[int] = mapped_column(Integer, default=45)
    position: Mapped[int] = mapped_column(Integer, default=1)

    program: Mapped[Program] = relationship(back_populates="exercises")

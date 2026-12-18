from datetime import datetime

from pydantic import BaseModel, Field

from app.models.coaching import ProgramLevel, SessionType
from app.schemas.user import ORMModel


class ExerciseRead(ORMModel):
    id: int
    name: str
    description: str
    sets: int
    reps: str
    duration_sec: int | None
    rest_sec: int
    position: int


class ProgramRead(ORMModel):
    id: int
    title: str
    slug: str
    description: str
    level: ProgramLevel
    session_type: SessionType
    duration_min: int
    objective: str
    progression: str
    video_url: str | None
    images: list
    exercises: list[ExerciseRead]


class LiveClassRead(ORMModel):
    id: int
    title: str
    class_type: str
    coach_id: int | None
    gym_id: int | None
    is_online: bool
    start_at: datetime
    duration_min: int
    capacity: int
    room: str
    description: str
    stream_url: str | None
    coach_name: str | None = None
    gym_name: str | None = None
    booked_count: int = 0
    spots_left: int = 0
    is_booked: bool = False


class BookingRead(ORMModel):
    id: int
    live_class_id: int
    status: str
    created_at: datetime
    cancelled_at: datetime | None
    live_class: LiveClassRead | None = None


class LiveClassCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    class_type: str
    gym_id: int | None = None
    is_online: bool = False
    start_at: datetime
    duration_min: int = Field(default=45, ge=15, le=180)
    capacity: int = Field(default=20, ge=1, le=200)
    room: str = ""
    description: str = ""

from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.health import GoalStatus
from app.schemas.user import ORMModel


class MeasurementCreate(BaseModel):
    weight_kg: float = Field(gt=20, lt=400)
    height_cm: float | None = Field(default=None, gt=50, lt=260)
    body_fat_pct: float | None = Field(default=None, ge=0, le=70)
    notes: str = ""


class MeasurementRead(ORMModel):
    id: int
    weight_kg: float
    height_cm: float
    bmi: float
    body_fat_pct: float | None
    notes: str
    measured_at: datetime


class GoalCreate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    target_value: float = Field(gt=0)
    current_value: float = Field(default=0, ge=0)
    unit: str = Field(default="kg", max_length=30)
    deadline: date | None = None


class GoalUpdate(BaseModel):
    current_value: float | None = Field(default=None, ge=0)
    status: GoalStatus | None = None


class GoalRead(ORMModel):
    id: int
    title: str
    target_value: float
    current_value: float
    unit: str
    deadline: date | None
    status: GoalStatus
    created_at: datetime


class HealthStats(BaseModel):
    bmi: float | None
    bmi_label: str
    weight_kg: float | None
    height_cm: float | None
    weight_change_30d: float | None
    daily_calories_estimate: int | None
    daily_burn_estimate: int | None
    measurement_count: int
    disclaimer: str = "Estimations indicatives, sans valeur de diagnostic médical."

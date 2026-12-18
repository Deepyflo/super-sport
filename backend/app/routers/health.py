from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.health import Goal, Measurement
from app.models.user import User
from app.schemas.health import (
    GoalCreate,
    GoalRead,
    GoalUpdate,
    HealthStats,
    MeasurementCreate,
    MeasurementRead,
)
from app.services.health_service import HealthService

router = APIRouter(prefix="/health", tags=["Suivi physique"])


@router.get("/measurements", response_model=list[MeasurementRead])
def list_measurements(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[Measurement]:
    return HealthService(db).list_measurements(user.id)


@router.post("/measurements", response_model=MeasurementRead, status_code=status.HTTP_201_CREATED)
def add_measurement(
    payload: MeasurementCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Measurement:
    return HealthService(db).add_measurement(user.id, payload)


@router.get("/stats", response_model=HealthStats)
def stats(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> HealthStats:
    return HealthService(db).stats(user.id)


@router.get("/goals", response_model=list[GoalRead])
def list_goals(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[Goal]:
    return HealthService(db).list_goals(user.id)


@router.post("/goals", response_model=GoalRead, status_code=status.HTTP_201_CREATED)
def create_goal(
    payload: GoalCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Goal:
    return HealthService(db).create_goal(user.id, payload)


@router.patch("/goals/{goal_id}", response_model=GoalRead)
def update_goal(
    goal_id: int,
    payload: GoalUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Goal:
    return HealthService(db).update_goal(user.id, goal_id, payload)

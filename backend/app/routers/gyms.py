from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.deps import require_roles
from app.database.session import get_db
from app.models.gym import Gym
from app.models.user import User, UserRole
from app.schemas.gym import GymCreate, GymRead
from app.services.gym_service import GymService

router = APIRouter(prefix="/gyms", tags=["Salles"])


@router.get("", response_model=list[GymRead])
def list_gyms(db: Session = Depends(get_db)) -> list[Gym]:
    return GymService(db).list_gyms()


@router.post("", response_model=GymRead, status_code=status.HTTP_201_CREATED)
def create_gym(
    payload: GymCreate,
    _: User = Depends(require_roles(UserRole.ADMIN)),
    db: Session = Depends(get_db),
) -> Gym:
    return GymService(db).create_gym(payload)


@router.get("/{slug}")
def get_gym(slug: str, db: Session = Depends(get_db)) -> dict:
    detail = GymService(db).get_gym(slug)
    return {
        "gym": GymRead.model_validate(detail["gym"]),
        "upcoming_classes": detail["upcoming_classes"],
        "coaches": detail["coaches"],
    }

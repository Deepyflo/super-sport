from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.gym import Gym
from app.schemas.gym import GymRead
from app.services.gym_service import GymService

router = APIRouter(prefix="/gyms", tags=["Salles"])


@router.get("", response_model=list[GymRead])
def list_gyms(db: Session = Depends(get_db)) -> list[Gym]:
    return GymService(db).list_gyms()


@router.get("/{slug}")
def get_gym(slug: str, db: Session = Depends(get_db)) -> dict:
    detail = GymService(db).get_gym(slug)
    return {
        "gym": GymRead.model_validate(detail["gym"]),
        "upcoming_classes": detail["upcoming_classes"],
        "coaches": detail["coaches"],
    }

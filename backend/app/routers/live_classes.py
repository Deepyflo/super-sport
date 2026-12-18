from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.database.session import get_db
from app.models.live_class import LiveClass
from app.models.user import User, UserRole
from app.schemas.coaching import BookingRead, LiveClassCreate, LiveClassRead
from app.services.live_class_service import LiveClassService

router = APIRouter(tags=["Cours collectifs"])


@router.get("/classes", response_model=list[LiveClassRead])
def list_classes(
    class_type: str | None = None,
    online: bool | None = None,
    gym_id: int | None = None,
    db: Session = Depends(get_db),
) -> list[dict]:
    return LiveClassService(db).list_classes(class_type=class_type, online=online, gym_id=gym_id)


@router.get("/classes/{class_id}", response_model=LiveClassRead)
def get_class(
    class_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return LiveClassService(db).get_class(class_id, user.id)


@router.post(
    "/classes",
    response_model=LiveClassRead,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(UserRole.ADMIN, UserRole.COACH))],
)
def create_class(
    payload: LiveClassCreate,
    actor: User = Depends(require_roles(UserRole.ADMIN, UserRole.COACH)),
    db: Session = Depends(get_db),
) -> dict:
    live_class: LiveClass = LiveClassService(db).create_class(payload, actor)
    return LiveClassService(db).get_class(live_class.id, actor.id)


@router.post("/classes/{class_id}/bookings", response_model=LiveClassRead, status_code=status.HTTP_201_CREATED)
def book_class(
    class_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict:
    return LiveClassService(db).book(class_id, user.id)


@router.get("/bookings/me", response_model=list[BookingRead])
def my_bookings(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[dict]:
    return LiveClassService(db).my_bookings(user.id)


@router.delete("/bookings/{booking_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancel_booking(
    booking_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> None:
    LiveClassService(db).cancel(booking_id, user.id)

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.deps import require_roles
from app.database.session import get_db
from app.models.user import User, UserRole
from app.schemas.user import AdminUserCreate, AdminUserUpdate, UserRead
from app.services.auth_service import AuthService

router = APIRouter(prefix="/users", tags=["Utilisateurs"], dependencies=[Depends(require_roles(UserRole.ADMIN))])


@router.get("", response_model=list[UserRead])
def list_users(
    role: UserRole | None = Query(default=None),
    search: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[User]:
    return AuthService(db).list_users(role=role, search=search)


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: AdminUserCreate, db: Session = Depends(get_db)) -> User:
    return AuthService(db).create_user(payload)


@router.get("/{user_id}", response_model=UserRead)
def get_user(user_id: int, db: Session = Depends(get_db)) -> User:
    return AuthService(db).get_user(user_id)


@router.patch("/{user_id}", response_model=UserRead)
def update_user(
    user_id: int,
    payload: AdminUserUpdate,
    actor: User = Depends(require_roles(UserRole.ADMIN)),
    db: Session = Depends(get_db),
) -> User:
    return AuthService(db).admin_update_user(user_id, payload, actor)


@router.patch("/{user_id}/activation", response_model=UserRead)
def set_activation(
    user_id: int,
    active: bool,
    actor: User = Depends(require_roles(UserRole.ADMIN)),
    db: Session = Depends(get_db),
) -> User:
    return AuthService(db).set_active(user_id, active, actor)

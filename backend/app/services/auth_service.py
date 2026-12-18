from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, ForbiddenError, NotFoundError, UnauthorizedError
from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository
from app.schemas.user import (
    AdminUserCreate,
    AdminUserUpdate,
    ChangePasswordRequest,
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserRead,
    UserUpdate,
)


class AuthService:
    """Authentification, profil et gestion des comptes utilisateurs."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.users = UserRepository(db)

    def login(self, payload: LoginRequest) -> TokenResponse:
        user = self.users.get_by_username(payload.username)
        if not user or not verify_password(payload.password, user.hashed_password):
            raise UnauthorizedError("Identifiants invalides")
        if not user.is_active:
            raise ForbiddenError("Compte désactivé")
        token = create_access_token(str(user.id), user.role.value)
        return TokenResponse(access_token=token, user=UserRead.model_validate(user))

    def register(self, payload: RegisterRequest, role: UserRole = UserRole.MEMBER) -> TokenResponse:
        if self.users.get_by_username(payload.username):
            raise ConflictError("Nom d'utilisateur déjà utilisé")
        if self.users.get_by_email(payload.email):
            raise ConflictError("Adresse e-mail déjà utilisée")
        user = User(
            username=payload.username,
            email=payload.email,
            hashed_password=hash_password(payload.password),
            first_name=payload.first_name,
            last_name=payload.last_name,
            role=role,
        )
        self.users.add(user)
        self.db.commit()
        self.users.refresh(user)
        token = create_access_token(str(user.id), user.role.value)
        return TokenResponse(access_token=token, user=UserRead.model_validate(user))

    def get_user(self, user_id: int) -> User:
        user = self.users.get(user_id)
        if not user:
            raise NotFoundError("Utilisateur introuvable")
        return user

    def update_profile(self, user_id: int, payload: UserUpdate) -> UserRead:
        user = self.get_user(user_id)
        data = payload.model_dump(exclude_unset=True)
        if "email" in data and data["email"] != user.email:
            existing = self.users.get_by_email(data["email"])
            if existing and existing.id != user.id:
                raise ConflictError("Adresse e-mail déjà utilisée")
        for key, value in data.items():
            setattr(user, key, value)
        self.db.commit()
        self.users.refresh(user)
        return UserRead.model_validate(user)

    def change_password(self, user_id: int, payload: ChangePasswordRequest) -> None:
        user = self.get_user(user_id)
        if not verify_password(payload.current_password, user.hashed_password):
            raise UnauthorizedError("Mot de passe actuel incorrect")
        user.hashed_password = hash_password(payload.new_password)
        self.db.commit()

    # --- Administration ---
    def list_users(self, role: UserRole | None = None, search: str | None = None) -> list[User]:
        return self.users.list(role=role, search=search)

    def create_user(self, payload: AdminUserCreate) -> User:
        if self.users.get_by_username(payload.username):
            raise ConflictError("Nom d'utilisateur déjà utilisé")
        if self.users.get_by_email(payload.email):
            raise ConflictError("Adresse e-mail déjà utilisée")
        user = User(
            username=payload.username,
            email=payload.email,
            hashed_password=hash_password(payload.password),
            first_name=payload.first_name,
            last_name=payload.last_name,
            role=payload.role,
            is_active=payload.is_active,
        )
        self.users.add(user)
        self.db.commit()
        self.users.refresh(user)
        return user

    def admin_update_user(self, user_id: int, payload: AdminUserUpdate, actor: User) -> User:
        user = self.get_user(user_id)
        data = payload.model_dump(exclude_unset=True)
        if user.id == actor.id and data.get("is_active") is False:
            raise ForbiddenError("Impossible de désactiver son propre compte")
        if "email" in data and data["email"] != user.email:
            existing = self.users.get_by_email(data["email"])
            if existing and existing.id != user.id:
                raise ConflictError("Adresse e-mail déjà utilisée")
        for key, value in data.items():
            setattr(user, key, value)
        self.db.commit()
        self.users.refresh(user)
        return user

    def set_active(self, user_id: int, active: bool, actor: User) -> User:
        if user_id == actor.id and not active:
            raise ForbiddenError("Impossible de désactiver son propre compte")
        user = self.get_user(user_id)
        user.is_active = active
        self.db.commit()
        self.users.refresh(user)
        return user

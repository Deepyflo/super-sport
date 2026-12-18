from collections.abc import Callable

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenError, UnauthorizedError
from app.core.security import decode_access_token
from app.database.session import get_db
from app.models.user import User, UserRole
from app.repositories.user_repository import UserRepository

bearer_scheme = HTTPBearer(auto_error=False)


def get_active_user_from_token(token: str | None, db: Session) -> User | None:
    """Résout un utilisateur actif depuis un JWT (utilisé notamment par les WebSockets)."""
    if not token:
        return None
    try:
        payload = decode_access_token(token)
        user = UserRepository(db).get(int(payload.get("sub", 0)))
    except Exception:  # noqa: BLE001 - jeton invalide ou expiré
        return None
    if not user or not user.is_active:
        return None
    return user


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    if credentials is None:
        raise UnauthorizedError("Authentification requise")
    try:
        payload = decode_access_token(credentials.credentials)
    except Exception as exc:  # noqa: BLE001 - jeton invalide ou expiré
        raise UnauthorizedError("Jeton invalide ou expiré") from exc
    user = UserRepository(db).get(int(payload.get("sub", 0)))
    if not user or not user.is_active:
        raise UnauthorizedError("Utilisateur introuvable ou désactivé")
    return user


def require_roles(*roles: UserRole) -> Callable:
    def dependency(user: User = Depends(get_current_user)) -> User:
        if user.role not in roles:
            raise ForbiddenError("Permissions insuffisantes")
        return user

    return dependency

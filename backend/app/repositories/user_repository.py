from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User, UserRole
from app.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    model = User

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_by_username(self, username: str) -> User | None:
        return self.db.scalar(select(User).where(User.username == username))

    def get_by_email(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email))

    def list(self, role: UserRole | None = None, search: str | None = None) -> list[User]:
        stmt = select(User).order_by(User.id)
        if role:
            stmt = stmt.where(User.role == role)
        if search:
            pattern = f"%{search.lower()}%"
            stmt = stmt.where(
                User.username.ilike(pattern) | User.email.ilike(pattern) | User.first_name.ilike(pattern)
            )
        return list(self.db.scalars(stmt).all())

    def leaderboard(self, limit: int = 10) -> list[User]:
        stmt = select(User).where(User.is_active.is_(True), User.role == UserRole.MEMBER).order_by(
            User.xp.desc(), User.username
        ).limit(limit)
        return list(self.db.scalars(stmt).all())

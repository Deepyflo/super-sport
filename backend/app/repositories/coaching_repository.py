from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.coaching import Program, ProgramLevel, SessionType
from app.repositories.base import BaseRepository


class ProgramRepository(BaseRepository[Program]):
    model = Program

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list(
        self, level: ProgramLevel | None = None, session_type: SessionType | None = None
    ) -> list[Program]:
        stmt = (
            select(Program)
            .options(selectinload(Program.exercises))
            .where(Program.is_active.is_(True))
            .order_by(Program.id)
        )
        if level:
            stmt = stmt.where(Program.level == level)
        if session_type:
            stmt = stmt.where(Program.session_type == session_type)
        return list(self.db.scalars(stmt).unique().all())

    def get_with_exercises(self, program_id: int) -> Program | None:
        stmt = select(Program).options(selectinload(Program.exercises)).where(Program.id == program_id)
        return self.db.scalar(stmt)

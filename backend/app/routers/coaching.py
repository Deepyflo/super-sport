from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.coaching import Program, ProgramLevel, SessionType
from app.models.user import User
from app.schemas.coaching import ProgramRead
from app.services.coaching_service import CoachingService

router = APIRouter(prefix="/programs", tags=["Coaching virtuel"])


@router.get("", response_model=list[ProgramRead])
def list_programs(
    level: ProgramLevel | None = Query(default=None),
    session_type: SessionType | None = Query(default=None),
    db: Session = Depends(get_db),
) -> list[Program]:
    return CoachingService(db).list_programs(level=level, session_type=session_type)


@router.get("/{program_id}", response_model=ProgramRead)
def get_program(
    program_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Program:
    return CoachingService(db).get_program(program_id, user.id)

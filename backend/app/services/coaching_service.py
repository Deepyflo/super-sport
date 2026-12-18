from sqlalchemy.orm import Session

from app.core.exceptions import ForbiddenError, NotFoundError
from app.models.coaching import Program, ProgramLevel, SessionType
from app.models.subscription import Plan
from app.repositories.coaching_repository import ProgramRepository
from app.repositories.subscription_repository import PlanRepository, SubscriptionRepository


class CoachingService:
    """Programmes de coaching virtuel et règles d'accès selon la formule."""

    REQUIRED_PLAN: dict[ProgramLevel, int] = {
        ProgramLevel.BEGINNER: 0,      # BASIC et plus
        ProgramLevel.INTERMEDIATE: 1,  # PREMIUM et plus
        ProgramLevel.ADVANCED: 2,      # KING uniquement
    }

    def __init__(self, db: Session) -> None:
        self.db = db
        self.programs = ProgramRepository(db)
        self.plans = PlanRepository(db)
        self.subs = SubscriptionRepository(db)

    def list_programs(
        self, level: ProgramLevel | None = None, session_type: SessionType | None = None
    ) -> list[Program]:
        return self.programs.list(level=level, session_type=session_type)

    def get_program(self, program_id: int, user_id: int | None = None) -> Program:
        program = self.programs.get_with_exercises(program_id)
        if not program:
            raise NotFoundError("Programme introuvable")
        if user_id is not None:
            self.check_access(program, user_id)
        return program

    def _plan_rank(self, plan: Plan) -> int:
        from app.models.subscription import PlanCode

        return {PlanCode.BASIC: 0, PlanCode.PREMIUM: 1, PlanCode.KING: 2}[plan.code]

    def check_access(self, program: Program, user_id: int) -> None:
        sub = self.subs.get_active(user_id)
        if not sub:
            raise ForbiddenError("Un abonnement actif est requis pour accéder aux programmes")
        if self._plan_rank(sub.plan) < self.REQUIRED_PLAN[program.level]:
            raise ForbiddenError(
                f"Le niveau {program.level.value} nécessite une formule supérieure"
            )

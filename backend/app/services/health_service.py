from datetime import UTC, datetime, timedelta

from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleError, NotFoundError
from app.models.health import Goal, GoalStatus, Measurement
from app.models.user import User
from app.repositories.health_repository import GoalRepository, MeasurementRepository
from app.repositories.user_repository import UserRepository
from app.schemas.health import GoalCreate, GoalUpdate, HealthStats, MeasurementCreate


class HealthService:
    """Suivi physique : mesures, IMC, estimations et objectifs."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.measurements = MeasurementRepository(db)
        self.goals = GoalRepository(db)
        self.users = UserRepository(db)

    @staticmethod
    def compute_bmi(weight_kg: float, height_cm: float) -> float:
        if height_cm <= 0:
            raise BusinessRuleError("Taille invalide")
        height_m = height_cm / 100
        return round(weight_kg / (height_m * height_m), 1)

    @staticmethod
    def bmi_label(bmi: float) -> str:
        if bmi < 18.5:
            return "Insuffisance pondérale"
        if bmi < 25:
            return "Corpulence normale"
        if bmi < 30:
            return "Surpoids"
        return "Obésité"

    def add_measurement(self, user_id: int, payload: MeasurementCreate) -> Measurement:
        user = self.users.get(user_id)
        if not user:
            raise NotFoundError("Utilisateur introuvable")
        height = payload.height_cm or user.height_cm
        if not height:
            last = self.measurements.latest_for_user(user_id)
            height = last.height_cm if last else None
        if not height:
            raise BusinessRuleError("Renseignez votre taille pour calculer l'IMC")
        if payload.height_cm:
            user.height_cm = payload.height_cm
        measurement = Measurement(
            user_id=user_id,
            weight_kg=payload.weight_kg,
            height_cm=height,
            bmi=self.compute_bmi(payload.weight_kg, height),
            body_fat_pct=payload.body_fat_pct,
            notes=payload.notes,
        )
        self.measurements.add(measurement)
        self.db.commit()
        self.measurements.refresh(measurement)
        return measurement

    def list_measurements(self, user_id: int) -> list[Measurement]:
        return self.measurements.list_for_user(user_id)

    def stats(self, user_id: int) -> HealthStats:
        history = self.measurements.list_for_user(user_id)
        if not history:
            return HealthStats(
                bmi=None,
                bmi_label="Non calculé",
                weight_kg=None,
                height_cm=None,
                weight_change_30d=None,
                daily_calories_estimate=None,
                daily_burn_estimate=None,
                measurement_count=0,
            )
        latest = history[0]
        cutoff = datetime.now(UTC) - timedelta(days=30)
        older = next(
            (item for item in history if item.measured_at.replace(tzinfo=item.measured_at.tzinfo or UTC) <= cutoff),
            history[-1],
        )
        change = round(latest.weight_kg - older.weight_kg, 1) if older.id != latest.id else None

        user = self.users.get(user_id)
        age = 30
        if user and user.birth_date:
            age = max(16, datetime.now(UTC).date().year - user.birth_date.year)
        bmr = 10 * latest.weight_kg + 6.25 * latest.height_cm - 5 * age + (5 if user and user.role else -161)
        burn = int(bmr * 1.55)
        calories = int(bmr * 1.375)
        return HealthStats(
            bmi=latest.bmi,
            bmi_label=self.bmi_label(latest.bmi),
            weight_kg=latest.weight_kg,
            height_cm=latest.height_cm,
            weight_change_30d=change,
            daily_calories_estimate=calories,
            daily_burn_estimate=burn,
            measurement_count=len(history),
        )

    def list_goals(self, user_id: int) -> list[Goal]:
        return self.goals.list_for_user(user_id)

    def create_goal(self, user_id: int, payload: GoalCreate) -> Goal:
        goal = Goal(user_id=user_id, **payload.model_dump())
        self.goals.add(goal)
        self.db.commit()
        self.goals.refresh(goal)
        return goal

    def update_goal(self, user_id: int, goal_id: int, payload: GoalUpdate) -> Goal:
        goal = self.goals.get(goal_id)
        if not goal or goal.user_id != user_id:
            raise NotFoundError("Objectif introuvable")
        if payload.current_value is not None:
            goal.current_value = payload.current_value
        if payload.status is not None:
            goal.status = payload.status
        elif goal.current_value >= goal.target_value:
            goal.status = GoalStatus.ACHIEVED
        self.db.commit()
        self.goals.refresh(goal)
        return goal

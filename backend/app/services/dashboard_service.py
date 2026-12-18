from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.core.time import ensure_aware
from app.repositories.challenge_repository import ChallengeRepository, ParticipationRepository
from app.repositories.health_repository import MeasurementRepository
from app.repositories.live_class_repository import BookingRepository
from app.repositories.subscription_repository import SubscriptionRepository
from app.repositories.user_repository import UserRepository
from app.schemas.dashboard import DashboardSummary


class DashboardService:
    """Agrégation du tableau de bord personnel."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.users = UserRepository(db)
        self.subs = SubscriptionRepository(db)
        self.bookings = BookingRepository(db)
        self.measurements = MeasurementRepository(db)
        self.challenges = ChallengeRepository(db)
        self.participations = ParticipationRepository(db)

    def summary(self, user_id: int) -> DashboardSummary:
        user = self.users.get(user_id)
        active = self.subs.get_active(user_id)
        bookings = self.bookings.list_for_user(user_id)
        now = datetime.now(UTC)
        upcoming = [
            booking
            for booking in bookings
            if booking.status.value == "CONFIRMED"
            and booking.live_class
            and ensure_aware(booking.live_class.start_at) >= now
        ]
        upcoming.sort(key=lambda item: item.live_class.start_at)
        next_booking = None
        if upcoming:
            item = upcoming[0]
            next_booking = {
                "id": item.id,
                "title": item.live_class.title,
                "start_at": item.live_class.start_at.isoformat(),
                "coach_name": item.live_class.coach.full_name if item.live_class.coach else None,
                "is_online": item.live_class.is_online,
                "gym_name": item.live_class.gym.name if item.live_class.gym else None,
            }

        today = now.date()
        challenge = self.challenges.get_by_date(today) or self.challenges.latest_before(today)
        challenge_info = None
        if challenge:
            participation = self.participations.get_for_user(user_id, challenge.id)
            challenge_info = {
                "id": challenge.id,
                "title": challenge.title,
                "target_value": challenge.target_value,
                "unit": challenge.unit,
                "xp_reward": challenge.xp_reward,
                "status": participation.status.value if participation else None,
                "progress_value": participation.progress_value if participation else 0,
            }

        latest = self.measurements.latest_for_user(user_id)
        measurement_info = None
        if latest:
            measurement_info = {
                "weight_kg": latest.weight_kg,
                "bmi": latest.bmi,
                "measured_at": latest.measured_at.isoformat(),
            }

        recommendations = []
        if not active:
            recommendations.append("Choisissez un abonnement pour réserver des cours et accéder au coaching.")
        if challenge and not self.participations.get_for_user(user_id, challenge.id):
            recommendations.append("Rejoignez le défi du jour pour gagner de l'expérience.")
        if not latest:
            recommendations.append("Enregistrez votre première mesure pour suivre votre évolution.")
        if not upcoming:
            recommendations.append("Réservez un cours collectif cette semaine pour garder le rythme.")
        if not recommendations:
            recommendations.append("Belle régularité ! Continuez vos séances et vos défis quotidiens.")

        return DashboardSummary(
            user_xp=user.xp if user else 0,
            user_level=user.level if user else 1,
            active_subscription=(
                {
                    "id": active.id,
                    "plan": active.plan.code.value,
                    "name": active.plan.name,
                    "end_date": active.end_date.isoformat(),
                    "status": active.status.value,
                }
                if active
                else None
            ),
            next_booking=next_booking,
            bookings_count=len(bookings),
            today_challenge=challenge_info,
            last_measurement=measurement_info,
            recommendations=recommendations,
        )

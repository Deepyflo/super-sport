from datetime import UTC, datetime, timedelta

from sqlalchemy.orm import Session

from app.core.exceptions import (
    BusinessRuleError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
)
from app.core.time import ensure_aware
from app.models.live_class import Booking, BookingStatus, ClassType, LiveClass
from app.models.user import User, UserRole
from app.repositories.live_class_repository import BookingRepository, LiveClassRepository
from app.repositories.subscription_repository import SubscriptionRepository
from app.schemas.coaching import LiveClassCreate


class LiveClassService:
    """Planning des cours collectifs, réservations et règles d'accès."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.classes = LiveClassRepository(db)
        self.bookings = BookingRepository(db)
        self.subs = SubscriptionRepository(db)

    def list_classes(
        self,
        user_id: int | None = None,
        class_type: str | None = None,
        online: bool | None = None,
        gym_id: int | None = None,
    ) -> list[dict]:
        classes = self.classes.list(class_type=class_type, online=online, gym_id=gym_id)
        return [self._serialize(item, user_id) for item in classes]

    def _serialize(self, live_class: LiveClass, user_id: int | None = None) -> dict:
        booked = self.classes.count_confirmed(live_class.id)
        is_booked = False
        if user_id is not None:
            booking = self.bookings.get_for_user_class(user_id, live_class.id)
            is_booked = bool(booking and booking.status == BookingStatus.CONFIRMED)
        return {
            "id": live_class.id,
            "title": live_class.title,
            "class_type": live_class.class_type.value,
            "coach_id": live_class.coach_id,
            "gym_id": live_class.gym_id,
            "is_online": live_class.is_online,
            "start_at": live_class.start_at,
            "duration_min": live_class.duration_min,
            "capacity": live_class.capacity,
            "room": live_class.room,
            "description": live_class.description,
            "stream_url": live_class.stream_url,
            "coach_name": live_class.coach.full_name if live_class.coach else None,
            "gym_name": live_class.gym.name if live_class.gym else None,
            "booked_count": booked,
            "spots_left": max(live_class.capacity - booked, 0),
            "is_booked": is_booked,
        }

    def get_class(self, class_id: int, user_id: int | None = None) -> dict:
        live_class = self.classes.get(class_id)
        if not live_class:
            raise NotFoundError("Cours introuvable")
        return self._serialize(live_class, user_id)

    def create_class(self, payload: LiveClassCreate, actor: User) -> LiveClass:
        try:
            class_type = ClassType(payload.class_type)
        except ValueError as exc:
            raise BusinessRuleError("Type de cours inconnu") from exc
        if not payload.is_online and payload.gym_id is None:
            raise BusinessRuleError("Un cours en présentiel doit être rattaché à une salle")
        live_class = LiveClass(
            title=payload.title,
            class_type=class_type,
            coach_id=actor.id if actor.role == UserRole.COACH else None,
            gym_id=payload.gym_id,
            is_online=payload.is_online,
            start_at=payload.start_at,
            duration_min=payload.duration_min,
            capacity=payload.capacity,
            room=payload.room,
            description=payload.description,
            stream_url="https://super-sport.example/live" if payload.is_online else None,
        )
        self.classes.add(live_class)
        self.db.commit()
        self.classes.refresh(live_class)
        return live_class

    def book(self, class_id: int, user_id: int) -> dict:
        live_class = self.classes.get(class_id)
        if not live_class:
            raise NotFoundError("Cours introuvable")
        if ensure_aware(live_class.start_at) <= datetime.now(UTC):
            raise BusinessRuleError("Impossible de réserver un cours déjà commencé")

        subscription = self.subs.get_active(user_id)
        if not subscription:
            raise ForbiddenError("Un abonnement actif est requis pour réserver un cours")
        plan = subscription.plan
        if live_class.is_online and not plan.has_online_classes:
            raise ForbiddenError("Votre formule ne donne pas accès aux cours en ligne")

        existing = self.bookings.get_for_user_class(user_id, class_id)
        if existing and existing.status == BookingStatus.CONFIRMED:
            raise ConflictError("Vous avez déjà réservé ce cours")

        if self.classes.count_confirmed(class_id) >= live_class.capacity:
            raise BusinessRuleError("Ce cours est complet")

        now = datetime.now(UTC)
        week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        week_end = week_start + timedelta(days=7)
        if plan.max_bookings_per_week < 999:
            used = self.bookings.count_confirmed_between(user_id, week_start, week_end)
            if used >= plan.max_bookings_per_week:
                raise BusinessRuleError(
                    f"Limite de {plan.max_bookings_per_week} réservations par semaine atteinte pour la formule {plan.name}"
                )

        if existing:
            existing.status = BookingStatus.CONFIRMED
            existing.cancelled_at = None
            booking = existing
        else:
            booking = Booking(user_id=user_id, live_class_id=class_id, status=BookingStatus.CONFIRMED)
            self.bookings.add(booking)
        self.db.commit()
        return self.get_class(class_id, user_id) | {"booking_id": booking.id}

    def cancel(self, booking_id: int, user_id: int) -> None:
        booking = self.bookings.get(booking_id)
        if not booking or booking.user_id != user_id:
            raise NotFoundError("Réservation introuvable")
        if booking.status != BookingStatus.CONFIRMED:
            raise BusinessRuleError("Cette réservation n'est pas active")
        if ensure_aware(booking.live_class.start_at) <= datetime.now(UTC):
            raise BusinessRuleError("Impossible d'annuler un cours déjà commencé")
        booking.status = BookingStatus.CANCELLED
        booking.cancelled_at = datetime.now(UTC)
        self.db.commit()

    def my_bookings(self, user_id: int) -> list[dict]:
        result = []
        for booking in self.bookings.list_for_user(user_id):
            result.append(
                {
                    "id": booking.id,
                    "live_class_id": booking.live_class_id,
                    "status": booking.status.value,
                    "created_at": booking.created_at,
                    "cancelled_at": booking.cancelled_at,
                    "live_class": self._serialize(booking.live_class, user_id),
                }
            )
        return result

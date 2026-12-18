from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.models.gym import Gym
from app.repositories.gym_repository import GymRepository
from app.repositories.live_class_repository import LiveClassRepository


class GymService:
    """Salles de sport, équipements, cours et coachs associés."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.gyms = GymRepository(db)
        self.classes = LiveClassRepository(db)

    def list_gyms(self) -> list[Gym]:
        return self.gyms.list()

    def get_gym(self, slug_or_id: str) -> dict:
        gym = None
        if slug_or_id.isdigit():
            gym = self.gyms.get(int(slug_or_id))
        gym = gym or self.gyms.get_by_slug(slug_or_id)
        if not gym:
            raise NotFoundError("Salle introuvable")
        classes = self.classes.list(gym_id=gym.id)
        coaches = sorted(
            {
                item.coach.full_name: item.coach
                for item in classes
                if item.coach is not None
            }.values(),
            key=lambda coach: coach.full_name,
        )
        return {
            "gym": gym,
            "upcoming_classes": [
                {
                    "id": item.id,
                    "title": item.title,
                    "class_type": item.class_type.value,
                    "start_at": item.start_at,
                    "duration_min": item.duration_min,
                    "coach_name": item.coach.full_name if item.coach else None,
                }
                for item in classes
            ],
            "coaches": [{"id": c.id, "name": c.full_name} for c in coaches],
        }

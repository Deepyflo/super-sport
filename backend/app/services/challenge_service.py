from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleError, ConflictError, NotFoundError
from app.models.challenge import (
    Challenge,
    ChallengeParticipation,
    ParticipationStatus,
)
from app.models.user import User
from app.repositories.challenge_repository import ChallengeRepository, ParticipationRepository
from app.repositories.user_repository import UserRepository
from app.schemas.challenge import ChallengeRead, LeaderboardEntry


class ChallengeService:
    """Défis quotidiens, progression, récompenses et classement."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.challenges = ChallengeRepository(db)
        self.participations = ParticipationRepository(db)
        self.users = UserRepository(db)

    def _serialize(self, challenge: Challenge, user_id: int | None = None) -> ChallengeRead:
        participation = (
            self.participations.get_for_user(user_id, challenge.id) if user_id is not None else None
        )
        data = ChallengeRead.model_validate(challenge)
        if participation:
            data.participation_status = participation.status
            data.progress_value = participation.progress_value
        return data

    def today(self, user_id: int) -> ChallengeRead | None:
        challenge = self.challenges.get_by_date(datetime.now(UTC).date()) or self.challenges.latest_before(
            datetime.now(UTC).date()
        )
        return self._serialize(challenge, user_id) if challenge else None

    def list_challenges(self, user_id: int | None = None) -> list[ChallengeRead]:
        return [self._serialize(item, user_id) for item in self.challenges.list_all()]

    def get_challenge(self, challenge_id: int, user_id: int | None = None) -> ChallengeRead:
        challenge = self.challenges.get(challenge_id)
        if not challenge:
            raise NotFoundError("Défi introuvable")
        return self._serialize(challenge, user_id)

    def join(self, challenge_id: int, user_id: int) -> ChallengeRead:
        challenge = self.challenges.get(challenge_id)
        if not challenge:
            raise NotFoundError("Défi introuvable")
        if self.participations.get_for_user(user_id, challenge_id):
            raise ConflictError("Vous participez déjà à ce défi")
        participation = ChallengeParticipation(
            user_id=user_id, challenge_id=challenge_id, status=ParticipationStatus.IN_PROGRESS
        )
        self.participations.add(participation)
        self.db.commit()
        return self._serialize(challenge, user_id)

    def update_progress(self, challenge_id: int, user_id: int, value: int) -> ChallengeRead:
        challenge = self.challenges.get(challenge_id)
        if not challenge:
            raise NotFoundError("Défi introuvable")
        participation = self.participations.get_for_user(user_id, challenge_id)
        if not participation:
            raise BusinessRuleError("Rejoignez le défi avant d'enregistrer une progression")
        if participation.status == ParticipationStatus.COMPLETED:
            raise BusinessRuleError("Ce défi est déjà validé")
        if value < participation.progress_value:
            raise BusinessRuleError("La progression ne peut pas diminuer")
        participation.progress_value = min(value, challenge.target_value)

        # Récompense attribuée uniquement lorsque l'objectif est atteint.
        if participation.progress_value >= challenge.target_value:
            participation.status = ParticipationStatus.COMPLETED
            participation.completed_at = datetime.now(UTC)
            participation.xp_awarded = challenge.xp_reward
            user = self.users.get(user_id)
            if user:
                user.xp += challenge.xp_reward
        self.db.commit()
        return self._serialize(challenge, user_id)

    def my_history(self, user_id: int) -> list[dict]:
        result = []
        for participation in self.participations.list_for_user(user_id):
            result.append(
                {
                    "id": participation.id,
                    "challenge_id": participation.challenge_id,
                    "status": participation.status.value,
                    "progress_value": participation.progress_value,
                    "xp_awarded": participation.xp_awarded,
                    "completed_at": participation.completed_at,
                    "challenge": self._serialize(participation.challenge, user_id),
                }
            )
        return result

    def leaderboard(self, limit: int = 10) -> list[LeaderboardEntry]:
        entries = []
        for rank, user in enumerate(self.users.leaderboard(limit), start=1):
            entries.append(
                LeaderboardEntry(
                    rank=rank,
                    username=user.username,
                    full_name=user.full_name,
                    xp=user.xp,
                    level=user.level,
                    badges=self.participations.count_completed(user.id),
                )
            )
        return entries

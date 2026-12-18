from __future__ import annotations

from datetime import UTC, date, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.subscription import (
    Payment,
    PaymentStatus,
    Plan,
    PlanCode,
    Subscription,
    SubscriptionStatus,
)
from app.repositories.base import BaseRepository


class PlanRepository(BaseRepository[Plan]):
    model = Plan

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_by_code(self, code: PlanCode) -> Plan | None:
        return self.db.scalar(select(Plan).where(Plan.code == code))

    def list(self) -> list[Plan]:
        return list(self.db.scalars(select(Plan).order_by(Plan.price_cents)).all())


class SubscriptionRepository(BaseRepository[Subscription]):
    model = Subscription

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_for_user(self, user_id: int) -> list[Subscription]:
        stmt = select(Subscription).where(Subscription.user_id == user_id).order_by(Subscription.id.desc())
        return list(self.db.scalars(stmt).all())

    def get_active(self, user_id: int, today: date | None = None) -> Subscription | None:
        today = today or datetime.now(UTC).date()
        stmt = (
            select(Subscription)
            .where(
                Subscription.user_id == user_id,
                Subscription.status == SubscriptionStatus.ACTIVE,
                Subscription.end_date >= today,
            )
            .order_by(Subscription.end_date.desc())
        )
        return self.db.scalar(stmt)

    def has_payment(self, subscription_id: int) -> bool:
        return bool(
            self.db.scalar(
                select(func.count(Payment.id)).where(Payment.subscription_id == subscription_id)
            )
        )


class PaymentRepository(BaseRepository[Payment]):
    model = Payment

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_for_user(self, user_id: int) -> list[Payment]:
        stmt = select(Payment).where(Payment.user_id == user_id).order_by(Payment.id.desc())
        return list(self.db.scalars(stmt).all())

    def count_success_for_subscription(self, subscription_id: int) -> int:
        stmt = select(func.count(Payment.id)).where(
            Payment.subscription_id == subscription_id, Payment.status == PaymentStatus.SUCCESS
        )
        return int(self.db.scalar(stmt) or 0)

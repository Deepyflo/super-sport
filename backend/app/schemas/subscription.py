from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.subscription import PaymentStatus, PlanCode, SubscriptionStatus
from app.schemas.user import ORMModel


class PlanRead(ORMModel):
    id: int
    code: PlanCode
    name: str
    price_cents: int
    description: str
    features: list
    max_bookings_per_week: int
    has_coaching: bool
    has_online_classes: bool
    color: str


class PaymentRead(ORMModel):
    id: int
    subscription_id: int
    amount_cents: int
    currency: str
    status: PaymentStatus
    reference: str
    card_last4: str
    message: str
    created_at: datetime


class SubscriptionRead(ORMModel):
    id: int
    plan: PlanRead
    status: SubscriptionStatus
    start_date: date
    end_date: date
    auto_renew: bool
    created_at: datetime


class SubscribeRequest(BaseModel):
    plan_code: PlanCode
    card_number: str = Field(min_length=12, max_length=19, description="Numéro fictif, jamais stocké")
    auto_renew: bool = True


class SubscriptionResult(BaseModel):
    subscription: SubscriptionRead | None = None
    payment: PaymentRead
    success: bool

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.subscription import Payment, Subscription
from app.models.user import User
from app.schemas.subscription import (
    PaymentRead,
    PlanRead,
    SubscribeRequest,
    SubscriptionRead,
    SubscriptionResult,
)
from app.services.subscription_service import SubscriptionService

router = APIRouter(tags=["Abonnements"])


class RenewRequest(BaseModel):
    card_number: str = Field(min_length=12, max_length=19)


@router.get("/plans", response_model=list[PlanRead])
def list_plans(db: Session = Depends(get_db)) -> list:
    return SubscriptionService(db).list_plans()


@router.get("/subscriptions/me", response_model=list[SubscriptionRead])
def my_subscriptions(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[Subscription]:
    return SubscriptionService(db).list_my_subscriptions(user.id)


@router.post("/subscriptions", response_model=SubscriptionResult, status_code=status.HTTP_201_CREATED)
def subscribe(
    payload: SubscribeRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SubscriptionResult:
    return SubscriptionService(db).subscribe(user.id, payload)


@router.post("/subscriptions/{subscription_id}/cancel", response_model=SubscriptionRead)
def cancel_subscription(
    subscription_id: int,
    immediate: bool = False,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Subscription:
    return SubscriptionService(db).cancel(user.id, subscription_id, immediate)


@router.post("/subscriptions/{subscription_id}/renew", response_model=SubscriptionResult)
def renew_subscription(
    subscription_id: int,
    payload: RenewRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SubscriptionResult:
    return SubscriptionService(db).renew(user.id, subscription_id, payload.card_number)


@router.get("/payments/me", response_model=list[PaymentRead])
def my_payments(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[Payment]:
    return SubscriptionService(db).list_my_payments(user.id)

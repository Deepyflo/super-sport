import secrets
from datetime import UTC, date, datetime, timedelta

from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleError, ForbiddenError, NotFoundError
from app.models.subscription import (
    Payment,
    PaymentStatus,
    Plan,
    PlanCode,
    Subscription,
    SubscriptionStatus,
)
from app.repositories.subscription_repository import (
    PaymentRepository,
    PlanRepository,
    SubscriptionRepository,
)
from app.schemas.subscription import (
    PaymentRead,
    PlanRead,
    SubscribeRequest,
    SubscriptionRead,
    SubscriptionResult,
)


class SubscriptionService:
    """Formules, souscriptions, paiement simulé et droits d'accès."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.plans = PlanRepository(db)
        self.subs = SubscriptionRepository(db)
        self.payments = PaymentRepository(db)

    # --- Formules ---
    def list_plans(self) -> list[Plan]:
        return self.plans.list()

    def access_for(self, user_id: int) -> tuple[Subscription | None, Plan | None]:
        """Retourne la souscription active et la formule associée (ou None)."""
        sub = self.subs.get_active(user_id)
        return (sub, sub.plan) if sub else (None, None)

    def require_active(self, user_id: int) -> tuple[Subscription, Plan]:
        sub = self.subs.get_active(user_id)
        if not sub:
            raise ForbiddenError("Un abonnement actif est requis pour cette fonctionnalité")
        return sub, sub.plan

    # --- Souscriptions ---
    def list_my_subscriptions(self, user_id: int) -> list[Subscription]:
        return self.subs.list_for_user(user_id)

    def list_my_payments(self, user_id: int) -> list[Payment]:
        return self.payments.list_for_user(user_id)

    def subscribe(self, user_id: int, payload: SubscribeRequest) -> SubscriptionResult:
        plan = self.plans.get_by_code(payload.plan_code)
        if not plan:
            raise NotFoundError("Formule introuvable")

        today = datetime.now(UTC).date()
        current = self.subs.get_active(user_id, today)
        if current:
            raise BusinessRuleError("Un abonnement actif existe déjà. Renouvelez-le ou annulez-le d'abord.")

        # Paiement bancaire simulé : aucune donnée réelle n'est collectée ni conservée.
        digits = "".join(ch for ch in payload.card_number if ch.isdigit())
        if len(digits) < 12:
            raise BusinessRuleError("Numéro de carte fictif invalide")
        last4 = digits[-4:]
        reference = f"SIM-{secrets.token_hex(5).upper()}"
        # Règle de simulation : les cartes se terminant par 0000 sont refusées.
        simulated_status = PaymentStatus.DECLINED if last4 == "0000" else PaymentStatus.SUCCESS

        start = today
        duration_days = 90 if plan.code == PlanCode.KING else 30
        end = today + timedelta(days=duration_days)
        subscription = Subscription(
            user_id=user_id,
            plan_id=plan.id,
            status=SubscriptionStatus.ACTIVE if simulated_status == PaymentStatus.SUCCESS else SubscriptionStatus.PENDING,
            start_date=start,
            end_date=end,
            auto_renew=payload.auto_renew,
        )
        self.subs.add(subscription)
        payment = Payment(
            subscription_id=subscription.id,
            user_id=user_id,
            amount_cents=plan.price_cents,
            status=simulated_status,
            reference=reference,
            card_last4=last4,
            message="Paiement accepté (simulation)" if simulated_status == PaymentStatus.SUCCESS else "Paiement refusé par la banque simulée (carte en 0000)",
        )
        self.payments.add(payment)
        self.db.commit()
        self.subs.refresh(subscription)
        self.payments.refresh(payment)
        succeeded = simulated_status == PaymentStatus.SUCCESS
        return SubscriptionResult(
            subscription=SubscriptionRead.model_validate(subscription) if succeeded else None,
            payment=PaymentRead.model_validate(payment),
            success=succeeded,
        )

    def _own_subscription(self, user_id: int, subscription_id: int) -> Subscription:
        sub = self.subs.get(subscription_id)
        if not sub or sub.user_id != user_id:
            raise NotFoundError("Abonnement introuvable")
        return sub

    def cancel(self, user_id: int, subscription_id: int, immediate: bool = False) -> SubscriptionRead:
        sub = self._own_subscription(user_id, subscription_id)
        if sub.status != SubscriptionStatus.ACTIVE:
            raise BusinessRuleError("Seul un abonnement actif peut être annulé")
        if immediate:
            sub.status = SubscriptionStatus.CANCELLED
        sub.auto_renew = False
        self.db.commit()
        self.subs.refresh(sub)
        return SubscriptionRead.model_validate(sub)

    def renew(self, user_id: int, subscription_id: int, card_number: str) -> SubscriptionResult:
        sub = self._own_subscription(user_id, subscription_id)
        today = datetime.now(UTC).date()
        if sub.status == SubscriptionStatus.ACTIVE and sub.end_date >= today:
            raise BusinessRuleError("L'abonnement est encore actif, renouvellement inutile")
        digits = "".join(ch for ch in card_number if ch.isdigit())
        if len(digits) < 12:
            raise BusinessRuleError("Numéro de carte fictif invalide")
        last4 = digits[-4:]
        reference = f"SIM-{secrets.token_hex(5).upper()}"
        declined = last4 == "0000"
        payment = Payment(
            subscription_id=sub.id,
            user_id=user_id,
            amount_cents=sub.plan.price_cents,
            status=PaymentStatus.DECLINED if declined else PaymentStatus.SUCCESS,
            reference=reference,
            card_last4=last4,
            message="Paiement refusé par la banque simulée" if declined else "Renouvellement accepté (simulation)",
        )
        self.payments.add(payment)
        if not declined:
            sub.status = SubscriptionStatus.ACTIVE
            sub.start_date = today
            sub.end_date = today + timedelta(days=30)
        # Les paiements refusés restent dans l'historique des transactions fictives.
        self.db.commit()
        self.payments.refresh(payment)
        return SubscriptionResult(
            subscription=SubscriptionRead.model_validate(sub) if not declined else None,
            payment=PaymentRead.model_validate(payment),
            success=not declined,
        )

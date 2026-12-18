class DomainError(Exception):
    """Erreur métier générique traduite en réponse HTTP par FastAPI."""

    status_code = 400
    error_code = "domain_error"

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class BusinessRuleError(DomainError):
    status_code = 422
    error_code = "business_rule"


class UnauthorizedError(DomainError):
    status_code = 401
    error_code = "unauthorized"


class ForbiddenError(DomainError):
    status_code = 403
    error_code = "forbidden"


class NotFoundError(DomainError):
    status_code = 404
    error_code = "not_found"


class ConflictError(DomainError):
    status_code = 409
    error_code = "conflict"


class PaymentRequiredError(DomainError):
    status_code = 402
    error_code = "payment_required"

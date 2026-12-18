from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.dashboard import DashboardSummary
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["Tableau de bord"])


@router.get("/me", response_model=DashboardSummary)
def my_dashboard(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> DashboardSummary:
    return DashboardService(db).summary(user.id)

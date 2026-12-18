from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.nutrition import NutritionTip, Recipe
from app.repositories.nutrition_repository import NutritionTipRepository, RecipeRepository


class NutritionService:
    """Conseils nutritionnels du jour et recettes équilibrées."""

    def __init__(self, db: Session) -> None:
        self.db = db
        self.tips = NutritionTipRepository(db)
        self.recipes = RecipeRepository(db)

    def tip_of_day(self) -> NutritionTip | None:
        today = datetime.now(UTC).date()
        return self.tips.get_by_date(today) or self.tips.latest()

    def list_tips(self) -> list[NutritionTip]:
        return self.tips.list_all()

    def list_recipes(self, meal_type: str | None = None) -> list[Recipe]:
        return self.recipes.list(meal_type=meal_type)

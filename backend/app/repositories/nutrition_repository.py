from __future__ import annotations

from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.nutrition import NutritionTip, Recipe
from app.repositories.base import BaseRepository


class NutritionTipRepository(BaseRepository[NutritionTip]):
    model = NutritionTip

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_by_date(self, day: date) -> NutritionTip | None:
        return self.db.scalar(select(NutritionTip).where(NutritionTip.tip_date == day))

    def latest(self) -> NutritionTip | None:
        return self.db.scalar(select(NutritionTip).order_by(NutritionTip.tip_date.desc()).limit(1))

    def list_all(self) -> list[NutritionTip]:
        return list(self.db.scalars(select(NutritionTip).order_by(NutritionTip.tip_date)).all())


class RecipeRepository(BaseRepository[Recipe]):
    model = Recipe

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list(self, meal_type: str | None = None) -> list[Recipe]:
        stmt = select(Recipe).order_by(Recipe.id)
        if meal_type:
            stmt = stmt.where(Recipe.meal_type == meal_type)
        return list(self.db.scalars(stmt).all())

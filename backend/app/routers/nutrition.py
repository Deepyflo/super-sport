from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.nutrition import NutritionTip, Recipe
from app.schemas.nutrition import NutritionTipRead, RecipeRead
from app.services.nutrition_service import NutritionService

router = APIRouter(prefix="/nutrition", tags=["Nutrition"])


@router.get("/tips/today", response_model=NutritionTipRead | None)
def tip_of_day(db: Session = Depends(get_db)) -> NutritionTip | None:
    return NutritionService(db).tip_of_day()


@router.get("/tips", response_model=list[NutritionTipRead])
def list_tips(db: Session = Depends(get_db)) -> list[NutritionTip]:
    return NutritionService(db).list_tips()


@router.get("/recipes", response_model=list[RecipeRead])
def list_recipes(meal_type: str | None = None, db: Session = Depends(get_db)) -> list[Recipe]:
    return NutritionService(db).list_recipes(meal_type=meal_type)

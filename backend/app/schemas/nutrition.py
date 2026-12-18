from datetime import date

from app.schemas.user import ORMModel


class NutritionTipRead(ORMModel):
    id: int
    title: str
    content: str
    category: str
    icon: str
    tip_date: date


class RecipeRead(ORMModel):
    id: int
    title: str
    description: str
    meal_type: str
    calories: int
    protein_g: int
    carbs_g: int
    fat_g: int
    prep_min: int
    ingredients: list
    steps: list
    image_url: str

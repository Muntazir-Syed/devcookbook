import json
from pathlib import Path

from fastapi import APIRouter

router = APIRouter(prefix="/recipes", tags=["Recipes"])

DATA_FILE = Path("app/data/recipes.json")


@router.get("/")
def get_recipes():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        recipes = json.load(file)

    return {
        "recipes": recipes,
        "total": len(recipes)
    }
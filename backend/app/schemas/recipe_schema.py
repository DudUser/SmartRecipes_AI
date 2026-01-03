from pydantic import BaseModel
from typing import List

class RecipeRequest(BaseModel):
    ingredients: List[str]

class RecipeResponse(BaseModel):
    title: str
    ingredients: List[str]
    instructions: str
    difficulty: str
    prep_time: str
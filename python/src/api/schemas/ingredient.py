import uuid
from pydantic import BaseModel
from datetime import datetime


class IngredientSubmission(BaseModel):
    ingredient_definition_id: str
    name: str
    expiration_date: datetime
    added_date: datetime


class Ingredient(BaseModel):
    ingredient_id: uuid.UUID
    ingredient_definition_id: str
    name: str
    expiration_date: datetime
    added_date: datetime


class IngredientDefinition(BaseModel):
    ingredient_definition_id: str
    name: str
    min_temperature: float
    max_temperature: float

from datetime import datetime
from typing import Optional
from uuid import uuid4

from fastapi import APIRouter, Depends, UploadFile, Form, File
from dependencies.dao import provide_inventory_dao
from schemas.ingredient import Ingredient, IngredientSubmission
from services.mongo_inventory_dao import MongoDBInventoryDAO

router = APIRouter(prefix="/inventory", tags=["Inventory"])


@router.get("/")
async def get_inventory(
    inventory_dao: MongoDBInventoryDAO = Depends(provide_inventory_dao)
):
    inventory = await inventory_dao.get_all_ingredients()
    return inventory


@router.post("/")
async def add_to_inventory(
    ingredient_submission: IngredientSubmission,
    inventory_dao: MongoDBInventoryDAO = Depends(provide_inventory_dao)
):
    result = await inventory_dao.add_ingredient(Ingredient(
        ingredient_id=uuid4(),
        ingredient_definition_id=ingredient_submission.ingredient_definition_id,
        name=ingredient_submission.name,
        expiration_date=ingredient_submission.expiration_date,
        added_date=ingredient_submission.added_date,
    ))
    return result


@router.post("/register")
async def add_to_inventory_with_barcode(
    ingredient_upload_file: UploadFile = File(...),
    expiration_date: datetime = Form(...),
    added_date: datetime = Form(...),
    inventory_dao: MongoDBInventoryDAO = Depends(provide_inventory_dao)
) -> Optional[Ingredient]:
    result = await inventory_dao.add_ingredient_with_barcode(ingredient_upload_file, expiration_date, added_date)
    return result

from fastapi import APIRouter, Depends, HTTPException
from dependencies.dao import provide_ingredient_catalog_dao
from schemas.ingredient import IngredientDefinition
from services.mongo_ingredient_definitions_dao import MongoDBIngredientDefinitionsDAO

router = APIRouter(prefix="/ingredients", tags=["Ingredients Definitions"])


@router.get("/")
async def get_all_ingredient_definitions(
    ingredient_catalog_dao: MongoDBIngredientDefinitionsDAO = Depends(provide_ingredient_catalog_dao)
):
    ingredient_definitions = await ingredient_catalog_dao.get_all_ingredient_definitions()
    return ingredient_definitions


@router.post("/")
async def add_ingredient_definition(
    ingredient_definition: IngredientDefinition,
    ingredient_catalog_dao: MongoDBIngredientDefinitionsDAO = Depends(provide_ingredient_catalog_dao)
):
    try:
        added_ingredient_definition = await ingredient_catalog_dao.add_ingredient_definition(ingredient_definition)
        return added_ingredient_definition
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{ingredient_definition_id}")
async def get_ingredient_definition(
    ingredient_definition_id: str,
    ingredient_catalog_dao: MongoDBIngredientDefinitionsDAO = Depends(provide_ingredient_catalog_dao)
):
    ingredient_definition = await ingredient_catalog_dao.get_ingredient_definition(ingredient_definition_id)
    if not ingredient_definition:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return ingredient_definition

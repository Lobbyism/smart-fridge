from typing import Optional, List
from motor.motor_asyncio import AsyncIOMotorClient
from schemas.ingredient import IngredientDefinition


class MongoDBIngredientDefinitionsDAO:
    def __init__(self, mongodb_connection_string: str, mongodb_database: str, collection_name: str):
        self.client = AsyncIOMotorClient(mongodb_connection_string, uuidRepresentation="standard")
        self.database = self.client[mongodb_database]
        self.collection = self.database[collection_name]

    async def get_all_ingredient_definitions(self) -> List[IngredientDefinition]:
        ingredient_definitions_cursor = await self.collection.find({}).to_list(length=None)
        return [
            IngredientDefinition(
                ingredient_definition_id=ingredient_definition_document["ingredient_definition_id"],
                name=ingredient_definition_document["name"],
                min_temperature=ingredient_definition_document["min_temperature"],
                max_temperature=ingredient_definition_document["max_temperature"]
            )
            for ingredient_definition_document in ingredient_definitions_cursor
        ]

    async def get_ingredient_definition(self, ingredient_definition_id: str) -> Optional[IngredientDefinition]:
        ingredient_definition_document = await self.collection.find_one({"ingredient_definition_id": ingredient_definition_id})
        if ingredient_definition_document:
            return IngredientDefinition(
                ingredient_definition_id=ingredient_definition_document["ingredient_definition_id"],
                name=ingredient_definition_document["name"],
                min_temperature=ingredient_definition_document["min_temperature"],
                max_temperature=ingredient_definition_document["max_temperature"]
            )
        return None

    async def add_ingredient_definition(self, ingredient_definition: IngredientDefinition) -> IngredientDefinition:
        if await self.get_ingredient_definition(ingredient_definition.ingredient_definition_id):
            raise ValueError(f"Ingredient with ID '{ingredient_definition.ingredient_definition_id}' already exists.")
        await self.collection.insert_one(ingredient_definition.dict(by_alias=True))
        added_ingredient_definition = await self.get_ingredient_definition(ingredient_definition.ingredient_definition_id)
        return added_ingredient_definition

    async def get_ingredient_definition_by_keywords(self, keywords: List[str]) -> Optional[IngredientDefinition]:
        ingredient_definition_document = await self.collection.find_one({"ingredient_definition_id": {"$in": keywords}})
        if ingredient_definition_document:
            return await self.get_ingredient_definition(ingredient_definition_document["ingredient_definition_id"])
        return None

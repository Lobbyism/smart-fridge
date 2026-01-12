import re
import sys
from typing import List, Optional
from uuid import uuid4
from venv import logger
import requests
from datetime import datetime
from fastapi import UploadFile
from google.cloud import vision
from google.cloud.vision_v1 import AnnotateImageResponse
from motor.motor_asyncio import AsyncIOMotorClient
from schemas.ingredient import Ingredient, IngredientSubmission
from services.mongo_ingredient_definitions_dao import MongoDBIngredientDefinitionsDAO
from settings import Settings


sys.stdout.reconfigure(encoding='utf-8')


class MongoDBInventoryDAO:
    def __init__(self, mongodb_connection_string: str, mongodb_database: str, collection_name: str,
                 ingredient_catalog_dao: MongoDBIngredientDefinitionsDAO):
        self.client = AsyncIOMotorClient(mongodb_connection_string, uuidRepresentation="standard")
        self.database = self.client[mongodb_database]
        self.collection = self.database[collection_name]
        self.ingredient_catalog_dao = ingredient_catalog_dao

    async def add_ingredient(self, ingredient: Ingredient) -> Ingredient:
        ingredient_definition = await self.ingredient_catalog_dao.get_ingredient_definition(ingredient.ingredient_definition_id)
        if not ingredient_definition:
            logger.error(f"Ingredient Definition ID: {ingredient.ingredient_definition_id}")
            raise ValueError(f"Ingredient definition for ID {ingredient.ingredient_definition_id} not found.")
        result = await self.collection.insert_one(ingredient.dict())
        added_ingredient = await self.collection.find_one({"_id": result.inserted_id})
        return Ingredient(
            ingredient_definition_id=added_ingredient["ingredient_definition_id"],
            ingredient_id=added_ingredient["ingredient_id"],
            name=added_ingredient["name"],
            expiration_date=added_ingredient["expiration_date"],
            added_date=added_ingredient["added_date"]
        )

    async def get_all_ingredients(self) -> List[Ingredient]:
        ingredients_cursor = await self.collection.find({}).to_list(length=None)
        ingredients = []
        for ingredient in ingredients_cursor:
            ingredients.append(
                Ingredient(
                    ingredient_definition_id=ingredient["ingredient_definition_id"],
                    ingredient_id=ingredient["ingredient_id"],
                    name=ingredient["name"],
                    expiration_date=ingredient["expiration_date"],
                    added_date=ingredient["added_date"]
                )
            )
        return ingredients

    @staticmethod
    async def extract_barcode_from_image(ingredient_upload_file: UploadFile) -> str:
        image_data = await ingredient_upload_file.read()
        client = vision.ImageAnnotatorClient(client_options={
            "api_key": Settings().google_api_key
        })
        document: AnnotateImageResponse = client.annotate_image(request={
            "image": {"content": image_data},
            "features": [{"type": vision.Feature.Type.TEXT_DETECTION}]
        })
        barcode = ''.join(re.findall(r'\d+', document.text_annotations[0].description))
        return barcode

    @staticmethod
    def fetch_product_data_from_open_food_facts(barcode: str) -> dict:
        open_food_facts_response = requests.get(f"{Settings().open_food_facts_api}/{barcode}")
        open_food_facts_response.raise_for_status()
        product_data = open_food_facts_response.json()
        return product_data

    async def add_ingredient_with_barcode(self, ingredient_upload_file: UploadFile, expiration_date: datetime, added_date: datetime) -> Optional[Ingredient]:
        barcode = await self.extract_barcode_from_image(ingredient_upload_file)
        product_data = self.fetch_product_data_from_open_food_facts(barcode)
        keywords = product_data.get('product', {}).get("_keywords", {})
        matched_ingredient_definition = await self.ingredient_catalog_dao.get_ingredient_definition_by_keywords(
            keywords)
        print(f"[DEBUG]\nBarcode: {barcode}\nKeywords: {keywords}\nMatched Ingredient Definition: {matched_ingredient_definition}")
        if matched_ingredient_definition:
            return await self.add_ingredient(Ingredient(
                ingredient_definition_id=matched_ingredient_definition.ingredient_definition_id,
                ingredient_id=uuid4(),
                name=matched_ingredient_definition.name,
                expiration_date=expiration_date,
                added_date=added_date
            ))
        return None

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongo_connection_uri: str
    mongo_database: str
    mongo_collection_sensor: str
    mongo_collection_diagnostic: str
    mongo_collection_inventory: str
    mongo_collection_ingredient_definitions: str
    google_api_key: str
    open_food_facts_api: str

    class Config:
        env_file = os.path.join(os.path.dirname(__file__), ".env")

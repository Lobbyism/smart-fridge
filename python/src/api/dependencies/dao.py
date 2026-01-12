from fastapi import Depends
from services.mongo_diagnostic_dao import MongoDBDiagnosticDAO
from services.mongo_ingredient_definitions_dao import MongoDBIngredientDefinitionsDAO
from services.mongo_inventory_dao import MongoDBInventoryDAO
from services.mongo_temperature_dao import MongoDBSensorDAO
from settings import Settings


settings = Settings()


def provide_ingredient_catalog_dao() -> MongoDBIngredientDefinitionsDAO:
    return MongoDBIngredientDefinitionsDAO(
        settings.mongo_connection_uri,
        settings.mongo_database,
        settings.mongo_collection_ingredient_definitions
    )


def provide_inventory_dao(
        ingredient_catalog_dao: MongoDBIngredientDefinitionsDAO = Depends(provide_ingredient_catalog_dao)
) -> MongoDBInventoryDAO:
    return MongoDBInventoryDAO(
        settings.mongo_connection_uri,
        settings.mongo_database,
        settings.mongo_collection_inventory,
        ingredient_catalog_dao
    )


def provide_diagnostic_dao() -> MongoDBDiagnosticDAO:
    return MongoDBDiagnosticDAO(
        settings.mongo_connection_uri,
        settings.mongo_database,
        settings.mongo_collection_diagnostic
    )


def provide_sensor_dao() -> MongoDBSensorDAO:
    return MongoDBSensorDAO(
        settings.mongo_connection_uri,
        settings.mongo_database,
        settings.mongo_collection_sensor
    )


from typing import List
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime
from schemas.sensors import Temperature


class MongoDBSensorDAO:
    def __init__(self, mongodb_connection_string: str, mongodb_database: str, collection_name: str):
        self.client = AsyncIOMotorClient(mongodb_connection_string, uuidRepresentation="standard")
        self.database = self.client[mongodb_database]
        self.collection = self.database[collection_name]

    async def is_temperature_sensor_inactive(self, start_time: datetime, end_time: datetime) -> bool:
        cursor = self.collection.find({
            "timestamp": {
                "$gte": start_time,
                "$lte": end_time
            }
        })
        return len(await cursor.to_list(length=None)) == 0

    async def get_temperatures(self) -> List[Temperature]:
        temperatures_cursor = await self.collection.find({}).to_list(length=None)
        temperatures = []
        for temperature in temperatures_cursor:
            temperatures.append(
                Temperature(
                    sensor_type=temperature["sensor_type"],
                    timestamp=temperature["timestamp"],
                    temperature=temperature["temperature"],
                )
            )
        return temperatures

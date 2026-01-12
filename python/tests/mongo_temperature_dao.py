from datetime import datetime, timedelta
import unittest
from motor.motor_asyncio import AsyncIOMotorClient
from python.src.messaging.app import MongoDBTemperatureDAO


class MongoDBTemperatureDAOTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.mongo_connection_string = "mongodb://localhost:35001/?directConnection=true"
        self.database_name = "fridge_data"
        self.client = AsyncIOMotorClient(self.mongo_connection_string)
        self.database = self.client[self.database_name]
        self.temperature_collection = self.database["fridge_temperatures"]
        self.dao = MongoDBTemperatureDAO(self.mongo_connection_string, self.database_name)
        await self.temperature_collection.delete_many({})

    async def asyncTearDown(self):
        await self.temperature_collection.delete_many({})
        self.client.close()

    async def test_active_sensors(self):
        now = datetime.utcnow()
        await self.temperature_collection.insert_many([
            {"timestamp": now - timedelta(minutes=10), "temperature": 1.5},
            {"timestamp": now - timedelta(minutes=30), "temperature": 2.0}
        ])
        start_time = now - timedelta(hours=1)
        end_time = now
        is_inactive = await self.dao.is_temperature_sensor_inactive(start_time, end_time)
        self.assertFalse(is_inactive, "Sensor should be active, but marked inactive.")

    async def test_inactive_sensors(self):
        now = datetime.utcnow()
        await self.temperature_collection.insert_many([
            {"timestamp": now - timedelta(hours=2), "temperature": 1.5},
            {"timestamp": now - timedelta(hours=3), "temperature": 2.0}
        ])
        start_time = now - timedelta(minutes=20)
        end_time = now - timedelta(minutes=10)
        is_inactive = await self.dao.is_temperature_sensor_inactive(start_time, end_time)
        self.assertTrue(is_inactive, "Sensor should be inactive, but marked active.")

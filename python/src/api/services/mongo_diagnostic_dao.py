from motor.motor_asyncio import AsyncIOMotorClient
from schemas.diagnostic import DiagnosticResult


class MongoDBDiagnosticDAO:
    def __init__(self, mongodb_connection_string: str, mongodb_database: str, collection_name: str):
        self.client = AsyncIOMotorClient(mongodb_connection_string, uuidRepresentation="standard")
        self.database = self.client[mongodb_database]
        self.collection = self.database[collection_name]

    async def insert_diagnostic(self, diagnostic_result: DiagnosticResult):
        await self.collection.insert_one(diagnostic_result.dict())

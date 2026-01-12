from fastapi import APIRouter, Depends
from dependencies.dao import provide_sensor_dao
from services.mongo_temperature_dao import MongoDBSensorDAO

router = APIRouter(prefix="/sensors", tags=["Sensors"])


@router.get("/temperatures")
async def get_temperatures(
    sensor_dao: MongoDBSensorDAO = Depends(provide_sensor_dao)
):
    return await sensor_dao.get_temperatures()

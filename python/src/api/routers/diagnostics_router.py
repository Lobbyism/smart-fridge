from datetime import datetime
import pytz
from fastapi import APIRouter, Depends
from dependencies.dao import provide_diagnostic_dao, provide_sensor_dao
from schemas.diagnostic import DiagnosticTimeRange, DiagnosticResult
from services.mongo_diagnostic_dao import MongoDBDiagnosticDAO
from services.mongo_temperature_dao import MongoDBSensorDAO

TIMEZONE = pytz.timezone("America/Toronto")
router = APIRouter(prefix="/diagnostics", tags=["Diagnostics"])


@router.get("/inactive_sensors")
async def get_inactive_sensors(
    time_range: DiagnosticTimeRange,
    temperature_dao: MongoDBSensorDAO = Depends(provide_sensor_dao)
):
    is_inactive = await temperature_dao.is_temperature_sensor_inactive(time_range.start_time, time_range.end_time)
    print(time_range.start_time, time_range.end_time, is_inactive)
    return DiagnosticResult(
        is_sensor_inactive=is_inactive,
        timestamp=datetime.now(TIMEZONE).isoformat()
    )


@router.post("/")
async def add_diagnostic_result(
    diagnostic_result: DiagnosticResult,
    diagnostic_dao: MongoDBDiagnosticDAO = Depends(provide_diagnostic_dao)
):
    await diagnostic_dao.insert_diagnostic(diagnostic_result)

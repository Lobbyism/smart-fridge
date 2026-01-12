from pydantic import BaseModel
from datetime import datetime


class DiagnosticTimeRange(BaseModel):
    start_time: datetime
    end_time: datetime


class DiagnosticResult(BaseModel):
    is_sensor_inactive: bool
    timestamp: datetime

from datetime import datetime
from pydantic import BaseModel


class Temperature(BaseModel):
    timestamp: datetime
    temperature: float
    sensor_type: str

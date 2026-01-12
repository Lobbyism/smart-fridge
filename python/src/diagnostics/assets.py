import requests
from dagster import asset
from datetime import datetime, timedelta
import pytz

SMART_FRIDGE_API_URL = "http://api:8000"
TIMEZONE = pytz.timezone("America/Toronto")


@asset
def diagnostic():
    end_time = datetime.now(TIMEZONE)
    start_time = end_time - timedelta(minutes=5)
    try:
        response = requests.get(f"{SMART_FRIDGE_API_URL}/diagnostics/inactive_sensors", json={
            "start_time": start_time.isoformat(),
            "end_time": end_time.isoformat()
        })
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise


@asset
def log_diagnostic_result(diagnostic):
    try:
        response = requests.post(f"{SMART_FRIDGE_API_URL}/diagnostics", json=diagnostic)
        response.raise_for_status()
    except requests.RequestException as e:
        raise

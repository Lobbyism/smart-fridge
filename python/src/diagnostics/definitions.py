from dagster import Definitions, load_assets_from_modules, ScheduleDefinition, AssetSelection
import assets

all_assets = load_assets_from_modules([assets])
diagnoses_schedule = ScheduleDefinition(
    name="diagnoses_schedule",
    target=AssetSelection.all(),
    cron_schedule="*/1 * * * *",
    execution_timezone="America/Toronto",
)
defs = Definitions(
    assets=all_assets,
    schedules=[diagnoses_schedule]
)

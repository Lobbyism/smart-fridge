from dagster import repository
from assets import diagnostic, log_diagnostic_result
from definitions import diagnoses_schedule


@repository
def repository():
    return [
        diagnostic,
        log_diagnostic_result,
        diagnoses_schedule
    ]

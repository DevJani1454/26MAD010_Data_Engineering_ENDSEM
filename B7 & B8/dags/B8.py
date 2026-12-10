from datetime import timedelta

import pendulum
from airflow.sdk import dag, task
from airflow.timetables.trigger import (
    CronTriggerTimetable,
    DeltaTriggerTimetable,
)


start = pendulum.datetime(2026, 12, 7, 0, 0, tz="Asia/Kolkata")
end = pendulum.datetime(2026, 12, 12, 23, 59, tz="Asia/Kolkata")


@dag(
    dag_id="weekday_9am",
    schedule=CronTriggerTimetable(
        "0 9 * * MON-FRI",
        timezone="Asia/Kolkata",
    ),
    start_date=start,
    end_date=end,
    catchup=True,
)
def weekday_9am():
    @task
    def run_task():
        print("DAG run")

    run_task()


@dag(
    dag_id="daily_9am",
    schedule=CronTriggerTimetable(
        "0 9 * * *",
        timezone="Asia/Kolkata",
    ),
    start_date=start,
    end_date=end,
    catchup=True,
)
def daily_9am():
    @task
    def run_task():
        print("DAG run")

    run_task()


@dag(
    dag_id="every_two_days",
    schedule=DeltaTriggerTimetable(
        timedelta(days=2),
        timezone="Asia/Kolkata",
    ),
    start_date=start,
    end_date=end,
    catchup=True,
)
def every_two_days():
    @task
    def run_task():
        print("DAG run")

    run_task()


weekday_9am()
daily_9am()
every_two_days()

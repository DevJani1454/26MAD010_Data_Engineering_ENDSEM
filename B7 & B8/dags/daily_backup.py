import pendulum
from airflow.sdk import dag, task


@dag(
    dag_id="daily_backup",
    schedule="30 23 * * *",
    start_date=pendulum.datetime(2025, 1, 1, tz="Asia/Kolkata"),
    catchup=False,
)
def daily_backup():
    @task.bash
    def export_data():
        return "echo 'Exporting data'"

    @task
    def notify():
        print("Backup completed")

    export = export_data()
    notification = notify()

    export >> notification


daily_backup()

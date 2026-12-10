import pendulum
from airflow.sdk import dag, task
from airflow.utils.trigger_rule import TriggerRule


@dag(
    dag_id="gym_reminder",
    schedule="0 8 * * MON",
    start_date=pendulum.datetime(2026, 12, 7, tz="Asia/Kolkata"),
    catchup=False,
)
def gym_reminder():
    @task
    def check_visits():
        return {"member": "Neel", "visits": 6}

    @task.branch
    def decide(member_data):
        if member_data["visits"] < 8:
            return "send_reminder"
        return "send_thanks"

    @task.bash
    def send_reminder():
        return "echo 'Reminder sent to Neel'"

    @task.bash
    def send_thanks():
        return "echo 'Thank you, Neel, for your visits'"

    @task(trigger_rule=TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS)
    def update_dashboard():
        print("Gym dashboard updated")

    visits = check_visits()
    branch = decide(visits)
    reminder = send_reminder()
    thanks = send_thanks()
    dashboard = update_dashboard()

    branch >> [reminder, thanks]
    [reminder, thanks] >> dashboard


gym_reminder()

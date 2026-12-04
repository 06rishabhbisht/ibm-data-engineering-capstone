"""Airflow DAG: extract, transform and load a web server access log."""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "<YOUR NAME>",
    "start_date": datetime.today(),
    "email": ["you@example.com"],
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG("process_web_log", default_args=default_args,
         description="Process web server log",
         schedule_interval=timedelta(days=1)) as dag:

    extract_data = BashOperator(
        task_id="extract_data",
        bash_command='cut -d" " -f1 /home/project/airflow/dags/capstone/accesslog.txt > /home/project/airflow/dags/capstone/extracted_data.txt')

    transform_data = BashOperator(
        task_id="transform_data",
        bash_command='grep -v "198.46.149.143" /home/project/airflow/dags/capstone/extracted_data.txt > /home/project/airflow/dags/capstone/transformed_data.txt')

    load_data = BashOperator(
        task_id="load_data",
        bash_command='tar -cvf /home/project/airflow/dags/capstone/weblog.tar /home/project/airflow/dags/capstone/transformed_data.txt')

    extract_data >> transform_data >> load_data

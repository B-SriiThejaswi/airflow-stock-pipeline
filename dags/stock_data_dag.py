from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.insert(0, "/opt/airflow/scripts")
from get_stock_data import fetch_stock, update_database

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5)
}

def run_stock_pipeline():
    stocks = ["AAPL", "MSFT", "GOOG"]
    for s in stocks:
        data = fetch_stock(s)
        update_database(s, data)

with DAG(
    "daily_stock_pipeline",
    default_args=default_args,
    description="Fetch stock data and update PostgreSQL",
    schedule_interval="@hourly",
    start_date=datetime(2025,12,6),
    catchup=False
) as dag:
    task = PythonOperator(
        task_id="fetch_and_update_stock_data",
        python_callable=run_stock_pipeline
    )

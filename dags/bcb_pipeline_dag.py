import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import pandas as pd
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

from src.extract import extract_all
from src.transform import transform
from src.load_sql import load_to_postgres
from src.load_mongo import load_to_mongo

def extract_task_func(**context):
    df = extract_all(
        start_date="01/01/2024",
        end_date="31/12/2024"
    )

    # salva no XCom como JSON
    context["ti"].xcom_push(key="raw_data", value = df.to_json(date_format="iso"))

def transform_task_func(**context):
    raw_json = context["ti"].xcom_pull(task_ids="extract_task", key="raw_data")

    df = pd.read_json(raw_json)
    df_clean = transform(df)
    
    context["ti"].xcom_push(key="clean_data", value=df_clean.to_json(date_format="iso"))

def load_sql_task_func(**context):
    clean_json = context["ti"].xcom_pull(task_ids="transform_task", key="clean_data")

    df = pd.read_json(clean_json)
    load_to_postgres(df)


def load_mongo_task_func(**context):
    clean_json = context["ti"].xcom_pull(task_ids="transform_task", key="clean_data")

    df = pd.read_json(clean_json)
    load_to_mongo(df)


with DAG(
    dag_id="bcb_financial_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["etl", "bcb", "financeiro"],
) as dag:
    extract_task = PythonOperator(
        task_id="extract_task",
        python_callable=extract_task_func
    )

    transform_task = PythonOperator(
        task_id="transform_task",
        python_callable=transform_task_func
    )

    load_sql_task = PythonOperator(
        task_id="load_sql_task",
        python_callable=load_sql_task_func
    )

    load_mongo_task = PythonOperator(
        task_id="load_mongo_task",
        python_callable=load_mongo_task_func
    )

    extract_task >> transform_task >> [load_sql_task, load_mongo_task]

if __name__ == "__main__":
    dag.test()
    

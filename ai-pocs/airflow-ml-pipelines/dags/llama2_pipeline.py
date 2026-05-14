from airflow import DAG
from datetime import datetime

from plugins.operators.inference_operator import InferenceOperator


with DAG(
    dag_id="llama2_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False
) as dag:

    inference_task = InferenceOperator(
        task_id="run_llama2_inference",
        endpoint="http://llama2-service:8000/infer",
        prompt="Hello AI"
    )

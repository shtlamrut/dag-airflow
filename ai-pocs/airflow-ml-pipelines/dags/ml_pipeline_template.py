from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import yaml


def load_config():
    with open("/opt/airflow/configs/llama2_config.yaml") as f:
        config = yaml.safe_load(f)
    print(config)


def preprocess():
    print("Running preprocessing step")


def inference():
    print("Running inference step")


def postprocess():
    print("Running postprocessing step")


default_args = {
    "owner": "ml-team",
    "start_date": datetime(2026, 1, 1),
    "retries": 1
}


with DAG(
    dag_id="ml_pipeline_template",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    tags=["ml", "template"]
) as dag:

    config_task = PythonOperator(
        task_id="load_config",
        python_callable=load_config
    )

    preprocess_task = PythonOperator(
        task_id="preprocess",
        python_callable=preprocess
    )

    inference_task = PythonOperator(
        task_id="inference",
        python_callable=inference
    )

    postprocess_task = PythonOperator(
        task_id="postprocess",
        python_callable=postprocess
    )

    (
        config_task
        >> preprocess_task
        >> inference_task
        >> postprocess_task
    )
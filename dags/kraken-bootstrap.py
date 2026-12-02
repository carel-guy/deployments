from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:b7e9b1d03417f754441d8f53b110324a90d99cbb'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/carel-guy/kraken-bootstrap:b7e9b1d03417f754441d8f53b110324a90d99cbb',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

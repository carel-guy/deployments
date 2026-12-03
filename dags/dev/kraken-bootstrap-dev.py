from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:ce7359eac71d49fe854d362a3d3d8aec194d6d0a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/carel-guy/kraken-bootstrap@sha256:eefb8167854935a1e8b2c69753a5ebd97c7bcc5d56884789a42d8fbc8179f4a2',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

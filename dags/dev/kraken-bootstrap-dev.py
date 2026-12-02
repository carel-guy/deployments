from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:1da5ae17c3cd8f2d8607eb804f1a0f17c23137f2'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/carel-guy/kraken-bootstrap@sha256:12b165e5fe59a01c76083841a29808636a6146ac36897b6778328ff4c04c14c0',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

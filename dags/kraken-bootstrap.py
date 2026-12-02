from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:096db364c6c31ac0c526465981d996341b6f3174'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/carel-guy/kraken-bootstrap:096db364c6c31ac0c526465981d996341b6f3174',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

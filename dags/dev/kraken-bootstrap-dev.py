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
        image='ghcr.io/carel-guy/kraken-bootstrap@sha256:0c8e259b3e6415144d52b8ca044bf0801d8f6a696597dc98edd3e489574d706b',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:90b938a016aa6ef413233985df368d93255c41a7'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-bootstrap@sha256:e1240acc8535d128a28b2af9e74a55e86de358db01151167703d2f33e9a9de57',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

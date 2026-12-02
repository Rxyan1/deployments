from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:b8976a66d7bf2c3e5b83ad2d244f80788d98e072'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-bootstrap@sha256:e54247099e466113a1c588bfaa6624a47005e921a67ed53b96758c74ec9b8874',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

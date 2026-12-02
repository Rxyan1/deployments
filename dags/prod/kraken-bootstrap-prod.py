from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:5c0d071dbe5e6cd999493a77410810a1cdd91edf'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-bootstrap@sha256:302b667dfd957b1d7f7bcfaa07f0d3405fc5f1eda5b9efaac89c439d87ce30ce',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )

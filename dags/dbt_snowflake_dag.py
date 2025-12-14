from datetime import datetime
from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig
from cosmos.profiles import SnowflakeUserPasswordProfileMapping
from pathlib import Path

dbt_snowflake_dag = DbtDag(
    dag_id="dbt_snowflake_dag",
    start_date=datetime(2023, 9, 10),
    schedule_interval="@daily",
    catchup=False,
    project_config=ProjectConfig(
        dbt_project_path=Path("/usr/local/airflow/dags/dbt/cosmosproject")
    ),
    execution_config=ExecutionConfig(
        dbt_executable_path="/usr/local/airflow/dbt_venv/bin/dbt"
    ),
    profile_config=ProfileConfig(
        profile_name="dbt_snowflake",
        target_name="dev",
        profile_mapping=SnowflakeUserPasswordProfileMapping(
            conn_id="snowflake_con",
            profile_args={
                "database": "dbt_db",
                "schema": "dbt_schema_airflow",
            },
        ),
    ),
)

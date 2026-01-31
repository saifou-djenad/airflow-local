from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def hello():
    print("Salut c'est Saifou, tout fonctionne 👏")

def say_end():
    print("Fin !")


with DAG(
    dag_id="hello_first_dag",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    
    task_hello = PythonOperator(
        task_id="say_hello",
        python_callable=hello,
    )

    task_end = PythonOperator(
        task_id="end",
        python_callable=say_end,
    )
    
    task_hello >> task_end
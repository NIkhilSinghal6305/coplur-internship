from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import os


DATA_FILE = "/opt/airflow/data/customers.csv"
OUTPUT_DIR = "/opt/airflow/output"

def extract_customers(ti):
    df = pd.read_csv(DATA_FILE)

    print("Customers Extracted")
    print(df)

    ti.xcom_push(
        key="customers",
        value=df.to_dict("records")
    )

def validate_data(ti):
    customers = ti.xcom_pull(
        key="customers",
        task_ids="extract_customers"
    )

    valid_customers = []

    for customer in customers:
        if customer["customer_id"] and customer["email"]:
            valid_customers.append(customer)

    print("Data Validated")
    print(valid_customers)

    ti.xcom_push(
        key="valid_customers",
        value=valid_customers
    )


def load_data(ti):
    valid_customers = ti.xcom_pull(
        key="valid_customers",
        task_ids="validate_data"
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    output_file = os.path.join(
        OUTPUT_DIR,
        "validated_customers.txt"
    )

    with open(output_file, "w") as file:
        for customer in valid_customers:
            file.write(str(customer) + "\n")

    print(f"Validated data saved to {output_file}")


def send_welcome_email(ti):
    customers = ti.xcom_pull(
        key="customers",
        task_ids="extract_customers"
    )

    print("Sending Welcome Emails...")

    for customer in customers:
        print(
            f"Welcome Email Sent To: "
            f"{customer['email']}"
        )


with DAG(
    dag_id="customer_etl_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_customers",
        python_callable=extract_customers
    )

    validate_task = PythonOperator(
        task_id="validate_data",
        python_callable=validate_data
    )

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_data
    )

    email_task = PythonOperator(
        task_id="send_welcome_email",
        python_callable=send_welcome_email
    )


    extract_task >> validate_task >> load_task
    extract_task >> email_task
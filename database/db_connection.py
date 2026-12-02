import psycopg2

def get_connection():
    connection = psycopg2.connect(
        host="localhost",
        database="etl_conveyor",
        user="postgres",
        password="ETL",
        port="5432"
    )
    return connection

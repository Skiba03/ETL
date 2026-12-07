import psycopg2

def get_connection():
    """
    Створення підключення до бази даних PostgreSQL.
    """
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="edbo_conveyor",
        user="postgres",
        password="ETL"
    )

    return connection

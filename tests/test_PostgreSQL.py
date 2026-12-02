import psycopg2
try:
    connection = psycopg2.connect(
        host="localhost",
        database="etl_conveyor",
        user="postgres",
        password="ETL",
        port="5432"
    )
    print("Successfully connected to PostgreSQL!")
    connection.close()
except Exception as error:
    print("Connection error:", error)

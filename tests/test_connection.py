from database.db_connection import get_connection

try:
    connection = get_connection()
    print("Вдале підключення до PostgreSQL!")
    cursor = connection.cursor()
    cursor.execute("SELECT current_database();")
    print("Актуальна база даних:", cursor.fetchone()[0])
    cursor.close()
    connection.close()
except Exception as error:
    print("Помилка підключення:", error)

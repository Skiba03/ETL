from database.db_connection import get_connection

def load_institution(institution):
    """
    Завантаження та оновлення контактної інформації
    навчального закладу в PostgreSQL.
    """

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        check_query = """
            SELECT id, address, phone, email, website, is_verified
            FROM educational_institutions
            WHERE name = %s AND source_url = %s
        """

        cursor.execute(
            check_query,
            (institution["name"], institution["source_url"])
        )

        existing_record = cursor.fetchone()

        new_values = (
            institution.get("address"),
            institution.get("phone"),
            institution.get("email"),
            institution["website"],
            institution.get("is_verified", False)
        )

        if existing_record:
            record_id = existing_record[0]
            old_values = existing_record[1:]

            if old_values == new_values:
                print("Контактна інформація не змінилася.")
                return True

            update_query = """
                UPDATE educational_institutions
                SET address = %s,
                    phone = %s,
                    email = %s,
                    website = %s,
                    is_verified = %s,
                    collected_at = CURRENT_TIMESTAMP
                WHERE id = %s
            """

            cursor.execute(
                update_query,
                (*new_values, record_id)
            )

            connection.commit()

            print(
                f"Контактну інформацію оновлено. ID: {record_id}"
            )

            return True

        else:
            insert_query = """
                INSERT INTO educational_institutions
                (name, address, phone, email, website, source_url, is_verified)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                institution["name"],
                institution.get("address"),
                institution.get("phone"),
                institution.get("email"),
                institution["website"],
                institution["source_url"],
                institution.get("is_verified", False)
            )

            cursor.execute(insert_query, values)
            connection.commit()

            print(
                f"Новий навчальний заклад додано: {institution['name']}"
            )

            return True

    except Exception as error:
        if connection:
            connection.rollback()

        print(f"Помилка завантаження даних: {error}")
        return False

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()

from psycopg2.extras import Json

from database.db_connection import get_connection

def load_institutions(institutions):
    """
    Завантаження перевірених даних до PostgreSQL.
    """
    connection = get_connection()

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO educational_institutions (
                edbo_id,
                name,
                institution_type,
                ownership,
                address,
                phone,
                email,
                website,
                source_url,
                raw_data
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s
            )
            ON CONFLICT (edbo_id)
            DO UPDATE SET
                name = EXCLUDED.name,
                institution_type = EXCLUDED.institution_type,
                ownership = EXCLUDED.ownership,
                address = EXCLUDED.address,
                phone = EXCLUDED.phone,
                email = EXCLUDED.email,
                website = EXCLUDED.website,
                source_url = EXCLUDED.source_url,
                raw_data = EXCLUDED.raw_data,
                collected_at = CURRENT_TIMESTAMP
        """

        for institution in institutions:
            cursor.execute(
                query,
                (
                    institution["edbo_id"],
                    institution["name"],
                    institution["institution_type"],
                    institution["ownership"],
                    institution["address"],
                    institution["phone"],
                    institution["email"],
                    institution["website"],
                    institution["source_url"],
                    Json(institution["raw_data"])
                )
            )

        connection.commit()

        return len(institutions)

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

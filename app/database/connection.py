from app.config import settings
import psycopg
from psycopg.rows import dict_row

def get_db():
    connection = None

    try:
        connection = psycopg.connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            dbname=settings.DB_NAME,
            user=settings.DB_USERNAME,
            password=settings.DB_PASSWORD,
            row_factory=dict_row

        )

        yield connection

    finally:
        if connection is not None:
            connection.close()

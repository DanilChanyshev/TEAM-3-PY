from psycopg import connect
from psycopg.rows import dict_row

from config.settings import settings


class DBClient:

    def __init__(self):
        self.connection = None

    # Подключиться в бд
    def open_connect(self):
        self.connection = connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            dbname=settings.DB_NAME,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD
        )
        return self.connection

    # Отправить запрос
    def execute(self, query):
        with self.connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query)
            return cursor.fetchall()

    # Закрыть подключение к бд
    def close_connection(self):
        self.connection.close()
        self.connection = None

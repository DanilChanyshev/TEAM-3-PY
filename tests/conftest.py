import pytest

from config.settings import settings


@pytest.fixture(scope="function") #Я убрал autouse = True, т.к это крашит UI тесты
def connect_db():
    # В окружении без настроенного подключения к БД не открываем соединение
    if not all(
        (
            settings.DB_HOST,
            settings.DB_PORT,
            settings.DB_NAME,
            settings.DB_USER,
            settings.DB_PASSWORD,
        )
    ):
        yield None
        return

    # Импортируем лениво, чтобы наличие драйвера БД не требовалось 
    # для запуска тестов, которые БД не используют.
    from database.db_client import DBClient

    db_client = DBClient()
    client = db_client.open_connect()
    try:
        yield db_client
    finally:
        client.close()

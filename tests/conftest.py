import pytest

from database.db_client import DBClient


@pytest.fixture(scope="function", autouse=True)
def connect_db():
    db_client = DBClient()
    client = db_client.open_connect()
    try:
        yield db_client
    finally:
        client.close()

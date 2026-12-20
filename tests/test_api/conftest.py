import pytest
import requests

from api.base_api import BaseApi


@pytest.fixture(scope='function', autouse=True)
def api_session(connect_db):
    session = requests.Session()
    BaseApi.set_session(session)
    try:
        yield session
    finally:
        BaseApi.set_session(None)
        session.close()

from database.db_client import DBClient


def test_db_connection():
    db = DBClient()
    try:
        db.open_connect()
        result = db.execute(
            "SELECT version();"
        )
        print(result)
        assert result is not None
    finally:
        db.close_connection()
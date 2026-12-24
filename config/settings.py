import os
from dotenv import load_dotenv


load_dotenv()

class Settings:
    @staticmethod
    def __get_env(name: str) -> str:
        value = os.getenv(name)
        if not value:
            raise RuntimeError(f"Environment variable {name} not set")
        return value

    # DATA BASE PARAM
    DB_HOST = __get_env("DB_HOST")
    DB_PORT = __get_env("DB_PORT")
    DB_NAME = __get_env("DB_NAME")
    DB_USER = __get_env("DB_USER")
    DB_PASSWORD = __get_env("DB_PASSWORD")

    # API BASE URL
    API_BASE_URL = __get_env("API_BASE_URL")


    # UI BASE URL
    UI_BASE_URL = __get_env("BASE_UI_URL")
    UI_USER = __get_env("USER_NAME")
    UI_PASSWORD = __get_env("PASSWORD")


settings = Settings()

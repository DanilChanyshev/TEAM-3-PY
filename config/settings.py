import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

def get_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Environment variable {name} not set")
    return value

class Settings:

    # DATA BASE PARAM
    DB_HOST = get_env("DB_HOST")
    DB_PORT = get_env("DB_PORT")
    DB_NAME = get_env("DB_NAME")
    DB_USER = get_env("DB_USER")
    DB_PASSWORD = get_env("DB_PASSWORD")

    # API BASE URL
    API_BASE_URL = get_env("API_BASE_URL")

    # UI BASE URL
    UI_BASE_URL = get_env("BASE_UI_URL")
    UI_USER = get_env("USER_NAME")
    UI_PASSWORD = get_env("PASSWORD")

settings = Settings()
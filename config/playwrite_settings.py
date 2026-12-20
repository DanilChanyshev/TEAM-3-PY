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


# DATA BASE PARAM
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# API BASE URL
API_BASE_URL = os.getenv("API_BASE_URL")

# UI BASE URL
UI_BASE_URL = os.getenv("BASE_UI_URL")

# UI CREDS
UI_USER = get_env("USER_NAME")
UI_PASSWORD = os.getenv("PASSWORD")

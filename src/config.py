import os
from dotenv import load_dotenv

load_dotenv()


def get_db_config() -> dict:
    """Возвращает параметры подключения к базе данных PostgreSQL из файла .env."""
    return {
        "dbname": os.getenv("DB_NAME", "aeroplanes_db"),
        "user": os.getenv("DB_USER", "postgres"),
        "password": os.getenv("DB_PASSWORD", ""),
        "host": os.getenv("DB_HOST", "localhost"),
        "port": os.getenv("DB_PORT", "5432"),
    }

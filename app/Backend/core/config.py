import os
import sqlite3

from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

class DataBaseConfig:
    _db_env: str = os.getenv("DB_PATH", "sqlite.db")

    DB_PATH: Path = Path(_db_env) if Path(_db_env).is_absolute() else BASE_DIR / _db_env

    @classmethod
    def get_connection(cls):
        cls.DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(cls.DB_PATH, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT


class DBCreator:
    """Класс для создания базы данных и таблиц в PostgreSQL."""

    def __init__(self, db_params: dict) -> None:
        """Инициализация параметров подключения к PostgreSQL."""
        self.db_params = db_params

    def create_database(self) -> None:
        """Создает целевую базу данных, если она еще не существует."""
        target_db = self.db_params["dbname"]
        sys_params = self.db_params.copy()
        sys_params["dbname"] = "postgres"

        conn = psycopg2.connect(**sys_params)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT 1 FROM pg_database WHERE datname = %s;", (target_db,)
                )
                if not cur.fetchone():
                    cur.execute(f"CREATE DATABASE {target_db};")
                    print(f"База данных '{target_db}' успешно создана.")
        finally:
            conn.close()

    def create_tables(self) -> None:
        """Создает таблицы countries и aeroplanes в целевой базе данных."""
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS countries (
                        country_id SERIAL PRIMARY KEY,
                        country_name VARCHAR(100) UNIQUE NOT NULL,
                        lamin FLOAT NOT NULL,
                        lamax FLOAT NOT NULL,
                        lomin FLOAT NOT NULL,
                        lomax FLOAT NOT NULL
                    );
                    """
                )
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS aeroplanes (
                        aeroplane_id SERIAL PRIMARY KEY,
                        icao24 VARCHAR(20) NOT NULL,
                        callsign VARCHAR(20),
                        origin_country VARCHAR(100),
                        velocity FLOAT,
                        baro_altitude FLOAT,
                        country_id INT REFERENCES countries(country_id) ON DELETE CASCADE
                    );
                    """
                )
        print("Таблицы 'countries' и 'aeroplanes' успешно созданы.")

import psycopg2


class DBFiller:
    """Класс для заполнения таблиц PostgreSQL данными из API."""

    def __init__(self, db_params: dict) -> None:
        """Инициализация параметров подключения к базе данных."""
        self.db_params = db_params

    def clear_tables(self) -> None:
        """Очищает таблицы перед загрузкой свежих данных."""
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "TRUNCATE TABLE aeroplanes, countries RESTART IDENTITY CASCADE;"
                )

    def insert_country(self, country_data: dict) -> int:
        """
        Сохраняет страну в таблицу countries и возвращает её country_id.

        :param country_data: Словарь с именем страны и границами координат.
        :return: Идентификатор добавленной записи country_id.
        """
        query = """
            INSERT INTO countries (country_name, lamin, lamax, lomin, lomax)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING country_id;
        """
        values = (
            country_data["country_name"],
            country_data["lamin"],
            country_data["lamax"],
            country_data["lomin"],
            country_data["lomax"],
        )
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.execute(query, values)
                return cur.fetchone()[0]

    def insert_aeroplanes(self, aeroplanes: list[dict], country_id: int) -> None:
        """
        Массово сохраняет список самолетов для указанной страны.

        :param aeroplanes: Список словарей с данными о самолетах.
        :param country_id: Внешний ключ страны из таблицы countries.
        """
        if not aeroplanes:
            return

        query = """
            INSERT INTO aeroplanes (
                icao24, callsign, origin_country, velocity, baro_altitude, country_id
            )
            VALUES (%s, %s, %s, %s, %s, %s);
        """
        records = [
            (
                plane["icao24"],
                plane["callsign"],
                plane["origin_country"],
                plane["velocity"],
                plane["baro_altitude"],
                country_id,
            )
            for plane in aeroplanes
        ]
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.executemany(query, records)

import psycopg2


class DBManager:
    """Класс для управления данными и выполнения аналитических запросов в БД."""

    def __init__(self, db_params: dict) -> None:
        """Инициализация параметров подключения к базе данных."""
        self.db_params = db_params

    def _execute_query(self, query: str, params: tuple = None) -> list:
        """Выполняет SELECT-запрос и возвращает список строк результата."""
        with psycopg2.connect(**self.db_params) as conn:
            with conn.cursor() as cur:
                cur.execute(query, params)
                return cur.fetchall()

    def get_countries_and_aeroplanes_count(self) -> list[tuple]:
        """Получает список всех стран и количество самолетов в их воздушных пространствах."""
        query = """
            SELECT c.country_name, COUNT(a.aeroplane_id) AS planes_count
            FROM countries c
            LEFT JOIN aeroplanes a ON c.country_id = a.country_id
            GROUP BY c.country_name
            ORDER BY planes_count DESC;
        """
        return self._execute_query(query)

    def get_all_aeroplanes(self) -> list[tuple]:
        """Получает список всех воздушных судов с указанием страны, позывного, скорости и высоты."""
        query = """
            SELECT c.country_name, a.callsign, a.origin_country, a.velocity, a.baro_altitude
            FROM aeroplanes a
            JOIN countries c ON a.country_id = c.country_id;
        """
        return self._execute_query(query)

    def get_avg_speed(self) -> float:
        """Получает среднюю скорость по всем самолетам в м/с."""
        query = """
            SELECT ROUND(AVG(velocity)::numeric, 2)
            FROM aeroplanes
            WHERE velocity IS NOT NULL;
        """
        result = self._execute_query(query)
        return float(result[0][0]) if result and result[0][0] is not None else 0.0

    def get_aeroplanes_with_higher_speed(self) -> list[tuple]:
        """Получает список всех самолетов, у которых скорость выше средней."""
        query = """
            SELECT callsign, origin_country, velocity, baro_altitude
            FROM aeroplanes
            WHERE velocity > (
                SELECT AVG(velocity) FROM aeroplanes WHERE velocity IS NOT NULL
            )
            ORDER BY velocity DESC;
        """
        return self._execute_query(query)

    def get_aeroplanes_with_keyword(self, keyword: str) -> list[tuple]:
        """Получает список всех самолетов, в позывном которых содержатся переданные символы."""
        query = """
            SELECT callsign, origin_country, velocity, baro_altitude
            FROM aeroplanes
            WHERE callsign ILIKE %s;
        """
        return self._execute_query(query, (f"%{keyword}%",))

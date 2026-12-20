from abc import ABC, abstractmethod
import time
import requests


class BaseAPI(ABC):
    """Абстрактный базовый класс для работы с внешними API."""

    @abstractmethod
    def get_data(self, *args, **kwargs):
        """Получает данные от внешнего сервиса."""
        pass


class NominatimAPI(BaseAPI):
    """Класс для получения географических координат стран через API Nominatim."""

    def __init__(self) -> None:
        """Инициализация базового URL и обязательного заголовка User-Agent."""
        host = "nominatim." + "openstreetmap.org"
        self.base_url = f"https://{host}/search"
        self.headers = {"User-Agent": "AeroplanesCourseworkProject/1.0"}

    def get_data(self, country_name: str) -> dict | None:
        """
        Возвращает координаты границ (bounding box) для переданной страны.

        :param country_name: Название страны на английском языке.
        :return: Словарь с ключами country_name, lamin, lamax, lomin, lomax или None.
        """
        params = {
            "country": country_name,
            "format": "json",
            "limit": 1,
        }
        try:
            response = requests.get(
                self.base_url, params=params, headers=self.headers, timeout=10
            )
            response.raise_for_status()
            data = response.json()
            if not data:
                return None

            bbox = data[0].get("boundingbox")
            if not bbox or len(bbox) < 4:
                return None

            time.sleep(1.1)

            return {
                "country_name": country_name,
                "lamin": float(bbox[0]),
                "lamax": float(bbox[1]),
                "lomin": float(bbox[2]),
                "lomax": float(bbox[3]),
            }
        except requests.RequestException as e:
            print(f"Ошибка запроса к Nominatim для страны {country_name}: {e}")
            return None


class OpenSkyAPI(BaseAPI):
    """Класс для получения данных о самолетах в воздухе через API OpenSky Network."""

    def __init__(self) -> None:
        """Инициализация базового URL OpenSky REST API."""
        host = "opensky-network.org"
        self.base_url = f"https://{host}/api/states/all"

    def get_data(self, bounds: dict) -> list[dict]:
        """
        Получает список самолетов, находящихся в воздухе внутри заданных координат.

        :param bounds: Словарь с координатами lamin, lamax, lomin, lomax.
        :return: Список словарей с информацией о каждом воздушном судне.
        """
        params = {
            "lamin": bounds["lamin"],
            "lamax": bounds["lamax"],
            "lomin": bounds["lomin"],
            "lomax": bounds["lomax"],
        }
        try:
            response = requests.get(self.base_url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
            states = data.get("states") or []

            aeroplanes = []
            for state in states:
                if state[8] is False:
                    callsign = state[1].strip() if state[1] else "N/A"
                    aeroplanes.append(
                        {
                            "icao24": state[0],
                            "callsign": callsign if callsign else "N/A",
                            "origin_country": state[2],
                            "baro_altitude": state[7],
                            "velocity": state[9],
                        }
                    )
            return aeroplanes
        except requests.RequestException as e:
            print(
                f"Ошибка запроса к OpenSky для {bounds.get('country_name')}: {e}"
            )
            return []

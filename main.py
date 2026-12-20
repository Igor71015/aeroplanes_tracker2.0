from src.api import NominatimAPI, OpenSkyAPI
from src.config import get_db_config
from src.db_creator import DBCreator
from src.db_filler import DBFiller
from src.db_manager import DBManager


def main() -> None:
    """Основная функция запуска сбора данных и проверки работы DBManager."""
    countries = [
        "Spain",
        "France",
        "Germany",
        "Italy",
        "Poland",
        "Turkey",
        "Brazil",
        "Canada",
        "Japan",
        "Australia",
    ]

    db_params = get_db_config()

    creator = DBCreator(db_params)
    creator.create_database()
    creator.create_tables()

    nominatim = NominatimAPI()
    opensky = OpenSkyAPI()
    filler = DBFiller(db_params)
    filler.clear_tables()

    print("\nСбор данных о странах и самолетах...")
    for country in countries:
        bounds = nominatim.get_data(country)
        if not bounds:
            print(f"Не удалось получить координаты для {country}")
            continue

        country_id = filler.insert_country(bounds)
        aeroplanes = opensky.get_data(bounds)
        filler.insert_aeroplanes(aeroplanes, country_id)
        print(f"{country}: загружено {len(aeroplanes)} самолетов.")

    db_manager = DBManager(db_params)

    print("\n--- 1. Количество самолетов по странам ---")
    for country_name, count in db_manager.get_countries_and_aeroplanes_count():
        print(f"{country_name}: {count}")

    print("\n--- 2. Первые 5 самолетов из общего списка ---")
    all_planes = db_manager.get_all_aeroplanes()
    for plane in all_planes[:5]:
        print(plane)
    print(f"Всего самолетов в базе: {len(all_planes)}")

    print("\n--- 3. Средняя скорость самолетов ---")
    avg_speed = db_manager.get_avg_speed()
    print(f"{avg_speed} м/с")

    print("\n--- 4. Топ-5 самолетов со скоростью выше средней ---")
    fast_planes = db_manager.get_aeroplanes_with_higher_speed()
    for plane in fast_planes[:5]:
        print(plane)

    print("\n--- 5. Поиск по ключевому слову в позывном ('RYR') ---")
    keyword_planes = db_manager.get_aeroplanes_with_keyword("RYR")
    for plane in keyword_planes[:5]:
        print(plane)


if __name__ == "__main__":
    main()

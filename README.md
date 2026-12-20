# Aeroplanes Tracker

Курсовая работа по работе с базами данных PostgreSQL, библиотекой `psycopg2` и внешними REST API (`Nominatim` и `OpenSky Network`).

## Функционал проекта
1. Получение географических координат (`boundingbox`) для списка из 10 стран через **Nominatim API**.
2. Сбор актуальных данных о воздушных судах, находящихся в воздухе в воздушном пространстве этих стран, через **OpenSky Network API**.
3. Автоматическое создание базы данных `aeroplanes_db` и связанных таблиц `countries` и `aeroplanes` в **PostgreSQL**.
4. Аналитика и выборка данных через класс `DBManager`:
   - `get_countries_and_aeroplanes_count()` — список стран и количество самолетов в их воздушном пространстве;
   - `get_all_aeroplanes()` — полный список загруженных воздушных судов;
   - `get_avg_speed()` — средняя скорость полета по всем самолетам;
   - `get_aeroplanes_with_higher_speed()` — список самолетов со скоростью выше средней;
   - `get_aeroplanes_with_keyword(keyword)` — поиск самолетов по ключевому слову в позывном.

## Структура проекта
- `src/api.py` — классы `NominatimAPI` и `OpenSkyAPI` для взаимодействия с внешними сервисами;
- `src/config.py` — загрузка конфигурации подключения к БД из `.env`;
- `src/db_creator.py` — класс `DBCreator` для создания БД и таблиц;
- `src/db_filler.py` — класс `DBFiller` для сохранения данных в PostgreSQL;
- `src/db_manager.py` — класс `DBManager` с методами для SQL-запросов;
- `main.py` — точка входа в программу.

## Установка и запуск

1. Клонируйте репозиторий и перейдите в директорию проекта:
   ```bash
   git clone <ссылка_на_ваш_репозиторий>
   cd aeroplanes_tracker
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   # Для Windows:
   .venv\Scripts\activate
   # Для Linux/macOS:
   source .venv/bin/activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Создайте файл `.env` на основе `.env.example` и укажите свои параметры подключения к PostgreSQL:
   ```env
   DB_NAME=aeroplanes_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. Запустите программу:
   ```bash
   python main.py
   ```

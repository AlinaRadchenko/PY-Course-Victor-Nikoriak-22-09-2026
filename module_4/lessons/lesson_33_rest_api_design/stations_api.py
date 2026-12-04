"""Мінімальний API метеостанцій — урок 33, «Створюємо ендпоінти крок за кроком».

Це той самий код, який ноутбук уроку будує клітинка за клітинкою, зібраний в один файл.
Дані справжні: телеграми SYNOP 12 метеостанцій України з ogimet.com, розкодовані в базу SQLite
meteo_snapshot/meteo.db (оновити: python -m meteo_api.fetch_snapshot && python -m meteo_api.prepare_lesson_data).
Сервер працює з копією бази meteo_lesson.db, тож оригінал знімка не змінюється.

Запуск (з папки уроку):

    uvicorn stations_api:app --reload

Далі відкрий у браузері:

    http://127.0.0.1:8000/hello      — перший ендпоінт
    http://127.0.0.1:8000/stations   — список станцій
    http://127.0.0.1:8000/stations/33393/summary — збагачений результат: наші дані + три чужі API
    http://127.0.0.1:8000/docs       — інтерактивна документація: тут можна викликати будь-який ендпоінт
"""
import shutil
import sqlite3
from pathlib import Path

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Meteo API — урок 33")

# ----------------------------------------------------------------- база даних SQLite

HERE = Path(__file__).parent
DB_PATH = HERE / "meteo_lesson.db"            # робоча копія: її змінюють POST, PATCH, DELETE
if not DB_PATH.exists():
    shutil.copy(HERE / "meteo_snapshot" / "meteo.db", DB_PATH)


def query(sql, params=()):
    """SELECT → список словників: [{"id": 33345, "name": "Київ", ...}, ...]."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row          # рядок можна перетворити на dict
    rows = connection.execute(sql, params).fetchall()
    connection.close()
    return [dict(row) for row in rows]


def execute(sql, params=()):
    """INSERT / UPDATE / DELETE → скільки рядків змінилось."""
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.execute(sql, params)
    connection.commit()
    connection.close()
    return cursor.rowcount


# ----------------------------------------------------------------- форми тіла запиту

class StationIn(BaseModel):
    """Що клієнт надсилає, щоб створити станцію: усі три поля обов'язкові."""
    id: int
    name: str
    region: str


class StationPatch(BaseModel):
    """Що клієнт надсилає, щоб змінити станцію: будь-яке з полів, можна лише одне."""
    name: str | None = None
    region: str | None = None


class ObservationIn(BaseModel):
    """Нове спостереження: строк і температура."""
    time: str
    temperature: float


# ----------------------------------------------------------------- чужі API (ми — їхній клієнт)

def geocode(name):
    """Назва міста → координати, область, населення (Open-Meteo Geocoding). Не знайшли → None."""
    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": name, "count": 1, "language": "uk", "countryCode": "UA"},
        timeout=10,
    )
    response.raise_for_status()
    results = response.json().get("results")
    if not results:
        return None
    place = results[0]
    return {"latitude": place["latitude"], "longitude": place["longitude"],
            "region": place.get("admin1"), "population": place.get("population")}


def current_weather(latitude, longitude):
    """Погода «зараз» за прогнозною моделлю (Open-Meteo Forecast)."""
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": latitude, "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "wind_speed_unit": "ms", "timezone": "Europe/Kyiv"},
        timeout=10,
    )
    response.raise_for_status()
    current = response.json()["current"]
    return {"time": current["time"], "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"], "wind_speed": current["wind_speed_10m"]}


def sun_times(latitude, longitude):
    """Схід, захід сонця і тривалість дня сьогодні (Sunrise-Sunset)."""
    response = requests.get(
        "https://api.sunrise-sunset.org/json",
        params={"lat": latitude, "lng": longitude, "formatted": 0, "tzid": "Europe/Kyiv"},
        timeout=10,
    )
    response.raise_for_status()
    results = response.json()["results"]
    return {"sunrise": results["sunrise"][11:16], "sunset": results["sunset"][11:16],
            "day_length_hours": round(results["day_length"] / 3600, 1)}


COORDS = {}   # кеш: координати міста не змінюються, тож геокодер питаємо один раз на станцію


# ----------------------------------------------------------------- допоміжне

def find_station(station_id: int) -> dict:
    """Повернути станцію з бази або відповісти клієнту 404."""
    rows = query("SELECT id, name, region FROM stations WHERE id = ?", (station_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="Станцію не знайдено")
    return rows[0]


# ----------------------------------------------------------------- ендпоінти

@app.get("/hello")
def hello():
    return {"message": "Привіт! Це наш перший API"}


@app.get("/stations")
def list_stations():
    return query("SELECT id, name, region FROM stations ORDER BY id")


@app.get("/stations/{station_id}")
def get_station(station_id: int):
    return find_station(station_id)


@app.get("/stations/{station_id}/observations")
def list_observations(station_id: int, hour: int | None = None):
    find_station(station_id)
    sql = "SELECT time, temperature, pressure, wind_speed, humidity FROM observations WHERE station_id = ?"
    params = [station_id]
    if hour is not None:
        sql += " AND strftime('%H', time) = ?"
        params.append(f"{hour:02d}")
    return query(sql + " ORDER BY time", params)


@app.post("/stations", status_code=201)
def create_station(station: StationIn):
    if query("SELECT id FROM stations WHERE id = ?", (station.id,)):
        raise HTTPException(status_code=409, detail="Станція з таким id уже є")
    execute("INSERT INTO stations (id, name, region) VALUES (?, ?, ?)", (station.id, station.name, station.region))
    return find_station(station.id)


@app.patch("/stations/{station_id}")
def update_station(station_id: int, changes: StationPatch):
    find_station(station_id)
    for field, value in changes.model_dump(exclude_unset=True).items():
        execute(f"UPDATE stations SET {field} = ? WHERE id = ?", (value, station_id))
    return find_station(station_id)


@app.delete("/stations/{station_id}", status_code=204)
def delete_station(station_id: int):
    find_station(station_id)
    execute("DELETE FROM observations WHERE station_id = ?", (station_id,))
    execute("DELETE FROM stations WHERE id = ?", (station_id,))


@app.get("/stations/{station_id}/latest")
def latest_observation(station_id: int):
    find_station(station_id)
    rows = query("SELECT time, temperature, pressure, wind_speed, humidity FROM observations "
                 "WHERE station_id = ? ORDER BY time DESC LIMIT 1", (station_id,))
    if not rows:
        raise HTTPException(status_code=404, detail="Спостережень ще немає")
    return rows[0]


@app.post("/stations/{station_id}/observations", status_code=201)
def add_observation(station_id: int, observation: ObservationIn):
    find_station(station_id)
    if query("SELECT time FROM observations WHERE station_id = ? AND time = ?", (station_id, observation.time)):
        raise HTTPException(status_code=409, detail="Спостереження за цей строк уже є")
    execute("INSERT INTO observations (station_id, time, temperature) VALUES (?, ?, ?)",
            (station_id, observation.time, observation.temperature))
    return observation.model_dump()


@app.get("/stations/{station_id}/summary")
def station_summary(station_id: int):
    station = find_station(station_id)
    rows = query("SELECT time, temperature, pressure, wind_speed, humidity FROM observations "
                 "WHERE station_id = ? ORDER BY time DESC LIMIT 1", (station_id,))
    latest = rows[0] if rows else None
    try:
        if station_id not in COORDS:
            COORDS[station_id] = geocode(station["name"])
        place = COORDS[station_id]
        if place is None:
            raise HTTPException(status_code=502, detail="Геокодер не знайшов місто")
        weather = current_weather(place["latitude"], place["longitude"])
        sun = sun_times(place["latitude"], place["longitude"])
    except requests.RequestException:
        raise HTTPException(status_code=502, detail="Зовнішній сервіс не відповідає")
    return {"station": station, "observed": latest, "location": place, "forecast_now": weather, "sun": sun}

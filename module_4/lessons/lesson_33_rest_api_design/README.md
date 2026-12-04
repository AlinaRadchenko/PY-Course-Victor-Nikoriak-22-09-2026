# Урок 33. REST API: від проблеми до власного API

Урок веде від питання «навіщо програмам API» до власного API з базою даних. FastAPI з'являється лише в розділі 5 — як інструмент. Перед цим ми звертаємось до чужих API, розбираємо API бібліотек Python, проєктуємо свій API на папері й перевіряємо дизайн звичайною функцією.

Сторінка уроку в книзі: `docs/modules/m4/lesson_33.md` (на сайті курсу — «Модуль 4 → 33. REST → Урок»).

## Зміст

1. [Що лежить у папці](#що-лежить-у-папці)
2. [Порядок заняття](#порядок-заняття)
3. [Швидкий старт у Colab](#швидкий-старт-у-colab)
4. [Запуск на своєму комп'ютері](#запуск-на-своєму-компютері)
5. [Запуск API з файлу](#запуск-api-з-файлу)
6. [Чотири способи звернутися до API](#чотири-способи-звернутися-до-api)
7. [Ендпоінти нашого API](#ендпоінти-нашого-api)
8. [Чужі API уроку](#чужі-api-уроку)
9. [База даних](#база-даних)
10. [Презентації](#презентації)
11. [Тести](#тести)
12. [Якщо щось не працює](#якщо-щось-не-працює)
13. [Поглиблення](#поглиблення)

## Що лежить у папці

| Файл | Що це | Кому |
|---|---|---|
| `note_lesson_33_rest_student.ipynb` | ноутбук заняття: розв'язки задач прибрано | студенту |
| `note_lesson_33_rest.ipynb` | той самий ноутбук із розв'язками | викладачу |
| `Від проблеми до API.html` | інтерактивна презентація уроку (18 екранів), працює без інтернету | усім |
| `stations_api.py` | готовий API одним файлом: усе, що ноутбук будує клітинка за клітинкою | усім |
| `meteo_snapshot/meteo.db` | база SQLite: 12 станцій, 383 спостереження за 1–4 грудня 2026 | усім |
| `meteo_snapshot/synop.csv` | сирі телеграми SYNOP з ogimet.com — джерело бази | для довідки |
| `tests/test_stations_api.py` | тести API | викладачу |
| `README.md` | ця інструкція | усім |

Файли поглиблення (на основному занятті не потрібні):

| Файл | Що це |
|---|---|
| `note_lesson_33_rest_deep.ipynb`, `…_deep_student.ipynb` | ноутбук «Як проєктувати великий API» |
| `Як проєктують API.html` | презентація до поглиблення |
| `meteo_api/` | повний метеосервіс: декодер телеграм, версії API, GraphQL, gRPC, WebSocket |
| `weather_map/` | карта погоди на Streamlit — клієнт метеосервісу |
| `api_contract.py`, `demo_api.py` | приклади до поглиблення |
| `Dockerfile`, `docker-compose.yml` | запуск метеосервісу й карти в Docker |

Файли, які **створює ноутбук** під час роботи (їх немає в git, видаляти можна будь-коли):

- `meteo_lesson.db` — робоча копія бази, яку змінюють `POST`, `PATCH`, `DELETE`;
- `stations_report.csv` — звіт із розділу 14.

## Порядок заняття

| Крок | Розділи ноутбука | Що робимо | Орієнтовно |
|---|---|---|---|
| 1 | 0–1 | словник; проблема: дані в одного, програма в іншого | 10 хв |
| 2 | 2.1–2.5 | чужі API: НБУ, Open-Meteo, Sunrise-Sunset; склеюємо три в одну картку | 25 хв |
| 3 | 2.6 | ще вісім API: фінанси, свята, книжки, GitHub, Вікіпедія; що спільного і що різного | 20 хв |
| 4 | 2.7 | API бібліотек Python; власна міні-бібліотека `NbuClient` | 15 хв |
| 4а | 2.8 | міні-дослідження: житло в Європі очима українця — Eurostat + НБУ, два графіки й карта | 30 хв |
| 5 | 3 | наші дані: телеграма → база SQLite; функції `query` і `execute` | 15 хв |
| 6 | 4 | REST без фреймворку: три домовленості, дизайн на папері, `api(method, path)` | 25 хв |
| 7 | 5–6 | запускаємо FastAPI, перший ендпоінт, чотири способи звернутися | 15 хв |
| 8 | 7–9 | `GET`: список, одна станція, фільтр | 25 хв |
| 9 | 10–12 | `POST`, `PATCH`, `DELETE` | 30 хв |
| 10 | 13–14 | збагачений `/summary`; клієнти-програми | 20 хв |
| 11 | 15, задачі 1–4 | шпаргалка і практика | 30 хв |
| 12 | 16 | запуск поза ноутбуком | 10 хв |

Якщо часу мало, розділи 2.6–2.8 можна дати додому: розділи 3–16 від них не залежать. Самі вони йдуть ланцюжком: 2.8 користується функцією `ask` і адресою `NBU` з 2.6.

Презентацію зручно показувати **перед** відповідним кроком: екрани 1–7 перед розділом 2, екрани 8–11 перед розділами 3–4, екрани 12–15 перед розділом 5, екрани 16–18 наприкінці.

## Швидкий старт у Colab

1. Відкрий студентський ноутбук:
   <https://colab.research.google.com/github/NikoriakViktor/PY-Course-Victor-Nikoriak-22-09-2026/blob/main/module_4/lessons/lesson_33_rest_api_design/note_lesson_33_rest_student.ipynb>
2. Виконуй клітинки **зверху вниз**. Нічого встановлювати не треба: клітинка «Підготовка» сама поставить `fastapi` та `uvicorn` і завантажить базу з GitHub.
3. Сервер працює всередині Colab на `http://127.0.0.1:8033`. Звертатися до нього можна **лише з клітинок ноутбука** (`requests`, `!curl`). Відкрити цю адресу у своєму браузері не вийде: вона належить машині Colab, а не твоєму комп'ютеру. Щоб побачити API в браузері і сторінку `/docs`, запусти його в себе (наступні розділи).

## Запуск на своєму комп'ютері

Потрібен Python 3.10 або новіший (у коді є запис `int | None`). Команди нижче — для **PowerShell** у Windows. У Linux і macOS відрізняється лише активація середовища: `source .venv/bin/activate`.

```powershell
# 1. перейти в папку уроку
cd module_4\lessons\lesson_33_rest_api_design

# 2. створити й увімкнути віртуальне середовище
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. поставити бібліотеки основного уроку
pip install fastapi uvicorn requests pandas matplotlib plotly jupyter pytest httpx

# 4. відкрити ноутбук
jupyter notebook note_lesson_33_rest_student.ipynb
```

Якщо PowerShell не дає виконати `Activate.ps1`, один раз дозволь скрипти для свого користувача:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Повний набір бібліотек (разом із поглибленням) ставиться командою `pip install -r requirements.txt`.

## Запуск API з файлу

У ноутбуці сервер працює у фоні на порту 8033. У справжньому проєкті API живе у файлі й запускається з термінала:

```powershell
uvicorn stations_api:app --reload
```

- `stations_api` — ім'я файлу без `.py`;
- `app` — змінна з `FastAPI()` у цьому файлі;
- `--reload` — сервер сам перезапускається, коли ти зберігаєш файл.

Сервер слухає `http://127.0.0.1:8000`. Термінал при цьому зайнятий: запити роби з браузера або з **другого** вікна термінала. Зупинити сервер — `Ctrl+C`.

Перший запуск створює поруч файл `meteo_lesson.db` — робочу копію бази.

## Чотири способи звернутися до API

Сервер має бути запущений (попередній розділ).

**1. Браузер** — лише `GET`:

- <http://127.0.0.1:8000/hello>
- <http://127.0.0.1:8000/stations>
- <http://127.0.0.1:8000/stations/33345>
- <http://127.0.0.1:8000/stations/33393/observations?hour=12>
- <http://127.0.0.1:8000/stations/33393/summary>

**2. Сторінка `/docs`** — будь-який метод, без коду: <http://127.0.0.1:8000/docs>. Розгорни ендпоінт → **Try it out** → заповни поля → **Execute**. Нижче з'являться код відповіді, тіло і готова команда `curl`.

**3. Python і `requests`:**

```python
import requests

BASE = "http://127.0.0.1:8000"

print(requests.get(f"{BASE}/stations/33345").json())
print(requests.get(f"{BASE}/stations/33393/observations", params={"hour": 12}).json())

new = {"id": 33631, "name": "Ужгород", "region": "Закарпатська"}
response = requests.post(f"{BASE}/stations", json=new)        # json=, а не data=
print(response.status_code, response.json())                  # 201 {...}

print(requests.patch(f"{BASE}/stations/33631", json={"region": "Закарпаття"}).json())
print(requests.delete(f"{BASE}/stations/33631").status_code)  # 204
```

**4. Термінал.** У PowerShell 5 слово `curl` — це псевдонім іншої команди, тому пиши **`curl.exe`**:

```powershell
curl.exe http://127.0.0.1:8000/stations/33345
curl.exe "http://127.0.0.1:8000/stations/33393/observations?hour=12"
curl.exe -X DELETE -i http://127.0.0.1:8000/stations/33631
```

Надсилати JSON із PowerShell зручніше вбудованою командою. Текст кодуємо в UTF-8 явно, інакше кирилиця зіпсується:

```powershell
$body = '{"id": 33631, "name": "Ужгород", "region": "Закарпатська"}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/stations `
    -ContentType "application/json" `
    -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
```

PowerShell 5 може показати кирилицю у **відповіді** цієї команди «кракозябрами». Це лише відображення: у базу станція записалась правильно, перевір через `curl.exe http://127.0.0.1:8000/stations/33631` або в браузері.

У Linux, macOS і в клітинках ноутбука (`!curl …`) працює звичайний запис:

```bash
curl -X POST http://127.0.0.1:8000/stations \
     -H "Content-Type: application/json" \
     -d '{"id": 33631, "name": "Ужгород", "region": "Закарпатська"}'
```

## Ендпоінти нашого API

| Метод | Адреса | Що робить | SQL | Успіх | Помилки |
|---|---|---|---|---|---|
| `GET` | `/hello` | перевірка, що сервер живий | — | `200` | — |
| `GET` | `/stations` | список станцій | `SELECT` | `200` | — |
| `GET` | `/stations/{station_id}` | одна станція | `SELECT … WHERE id = ?` | `200` | `404`, `422` |
| `GET` | `/stations/{station_id}/observations?hour=12` | спостереження, можна за годиною | `SELECT … WHERE station_id = ?` | `200` | `404`, `422` |
| `GET` | `/stations/{station_id}/latest` | останнє спостереження (задача 1) | `SELECT … ORDER BY time DESC LIMIT 1` | `200` | `404` |
| `POST` | `/stations` | створити станцію | `INSERT` | `201` | `409`, `422` |
| `POST` | `/stations/{station_id}/observations` | додати спостереження (задача 2) | `INSERT` | `201` | `404`, `409`, `422` |
| `PATCH` | `/stations/{station_id}` | змінити назву чи область | `UPDATE` | `200` | `404`, `422` |
| `DELETE` | `/stations/{station_id}` | видалити станцію | `DELETE` | `204` | `404` |
| `GET` | `/stations/{station_id}/summary` | наші дані + три чужі API | `SELECT` + чужі API | `200` | `404`, `502` |

Номери станцій: 33135 Чернігів, 33275 Суми, 33301 Рівне, 33325 Житомир, 33345 Київ, 33393 Львів, 33415 Тернопіль, 33429 Хмельницький, 33506 Полтава, 33837 Одеса, 34300 Харків, 34504 Дніпро.

## Чужі API уроку

Усі безкоштовні, без ключа й реєстрації. Адресу з останнього стовпчика можна відкрити в браузері.

| API | Тема | Документація | Приклад |
|---|---|---|---|
| НБУ | фінанси | <https://bank.gov.ua/ua/open-data/api-dev> | <https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=EUR&json> |
| НБУ на дату | фінанси | там само | <https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=USD&date=20220223&json> |
| ПриватБанк | фінанси | <https://api.privatbank.ua/#p24/exchange> | <https://api.privatbank.ua/p24api/pubinfo?exchange&coursid=5> |
| Frankfurter | фінанси | <https://frankfurter.dev/> | <https://api.frankfurter.dev/v1/latest?base=EUR&symbols=USD,PLN,GBP> |
| CoinGecko | фінанси | <https://docs.coingecko.com/reference/simple-price> | <https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,uah> |
| Open-Meteo Geocoding | погода | <https://open-meteo.com/en/docs/geocoding-api> | <https://geocoding-api.open-meteo.com/v1/search?name=Львів&count=1&language=uk&countryCode=UA> |
| Open-Meteo Forecast | погода | <https://open-meteo.com/en/docs> | <https://api.open-meteo.com/v1/forecast?latitude=49.84&longitude=24.02&current=temperature_2m> |
| Open-Meteo Air Quality | погода (задача 4) | <https://open-meteo.com/en/docs/air-quality-api> | <https://air-quality-api.open-meteo.com/v1/air-quality?latitude=49.84&longitude=24.02&current=pm10,pm2_5> |
| Sunrise-Sunset | погода | <https://sunrise-sunset.org/api> | <https://api.sunrise-sunset.org/json?lat=49.84&lng=24.02&formatted=0> |
| Eurostat: індекс цін на житло | нерухомість | <https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_q/default/table> | <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hpi_q?format=JSON&geo=PL&unit=I15_Q&purchase=TOTAL&lastTimePeriod=4> |
| Eurostat: українці під тимчасовим захистом | міграція | <https://ec.europa.eu/eurostat/databrowser/view/migr_asytpsm/default/table> | <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/migr_asytpsm?format=JSON&citizen=UA&sex=T&age=TOTAL&unit=PER&lastTimePeriod=1> |
| Nager.Date | календар | <https://date.nager.at/Api> | <https://date.nager.at/api/v3/NextPublicHolidays/UA> |
| Open Library | книжки | <https://openlibrary.org/dev/docs/api/search> | <https://openlibrary.org/search.json?q=python+programming&limit=3> |
| GitHub | код | <https://docs.github.com/en/rest/repos/repos#get-a-repository> | <https://api.github.com/repos/fastapi/fastapi> |
| Вікіпедія | знання | <https://uk.wikipedia.org/api/rest_v1/> | <https://uk.wikipedia.org/api/rest_v1/page/summary/Львів> |

Бібліотеки Python, які є обгортками над веб-API (розділ 2.7; на занятті їх не встановлюємо): `yfinance`, `openmeteo-requests`, `PyGithub`, `python-telegram-bot`, `boto3`, `anthropic`, `openai`, `stripe`.

## База даних

`meteo_snapshot/meteo.db` — файл SQLite з двома таблицями:

```sql
CREATE TABLE stations (
    id      INTEGER PRIMARY KEY,   -- номер станції WMO
    name    TEXT NOT NULL,
    region  TEXT NOT NULL
);
CREATE TABLE observations (
    station_id   INTEGER NOT NULL REFERENCES stations(id),
    time         TEXT NOT NULL,     -- строк спостереження, UTC: 2026-12-01T12:00Z
    temperature  REAL NOT NULL,     -- °C
    pressure     REAL,              -- гПа
    wind_speed   REAL,              -- м/с
    humidity     REAL,              -- %
    PRIMARY KEY (station_id, time)
);
```

Ноутбук і `stations_api.py` працюють із **копією** `meteo_lesson.db`, тож оригінал не змінюється.

**Скинути базу до початкового стану** (після експериментів із `POST` і `DELETE`): зупини сервер і видали копію. Наступний запуск створить її заново.

```powershell
Remove-Item meteo_lesson.db
```

**Подивитися в базу без API:**

```powershell
python -c "import sqlite3; print(sqlite3.connect('meteo_snapshot/meteo.db').execute('SELECT * FROM stations').fetchall())"
```

**Оновити знімок свіжими телеграмами** (потрібен `pip install pymetdecoder`; після цього зміняться всі числа в ноутбуці):

```powershell
python -m meteo_api.fetch_snapshot --days 3
python -m meteo_api.prepare_lesson_data
```

## Презентації

Обидві — один HTML-файл без залежностей. Двічі клацни файл, і він відкриється в браузері. Перемикання: клавіші `←` `→`, кнопки внизу або крапки-екрани. Майже на кожному екрані праворуч є щось, що можна натиснути.

**`Від проблеми до API.html`** — до основного уроку, 18 екранів:

| Екрани | Тема | Що можна зробити |
|---|---|---|
| 1–2 | проблема | маршрут уроку; чотири способи поділитися даними |
| 3–5 | чужі API | розібрати адресу на частини; галерея з 12 API; передбачити відповідь НБУ |
| 6 | міні-дослідження | житло в Європі: перемкнути «місцева валюта / гривня / українців» |
| 7 | API бібліотек | порівняти `json.dumps` і веб-API |
| 8 | наші дані | виконати п'ять SQL-запитів до бази |
| 9–10 | дизайн REST | виправити «погані» адреси; таблиця дизайну з SQL за кожним рядком |
| 11 | API без фреймворку | викликати `api(method, path)` з будь-якою адресою |
| 12–15 | FastAPI | що дає фреймворк; шлях запиту до бази й назад; шлях, запит, тіло; тренажер кодів |
| 16 | клієнти | зібрати відповідь `/summary` з чотирьох джерел |
| 17–18 | підсумок | п'ять питань і шість речень |

У презентації справжні дані уроку, але вона **нікуди не звертається**: відповіді API в ній записані заздалегідь. Тому вона працює і без інтернету, і без запущеного сервера.

**`Як проєктують API.html`** — до поглиблення: ідемпотентність, пагінація, формат помилок, версії, типи API.

## Тести

```powershell
pytest tests/test_stations_api.py -q
```

Тести не потребують запущеного сервера й інтернету: кожен працює зі свіжою копією бази, а чужі API в тестах `/summary` підмінено. Усі тести папки (разом із поглибленням) — `pytest tests -q`; для них потрібен `pip install -r requirements.txt`.

Після зміни майстер-ноутбука онови студентський (команда з кореня репозиторію):

```powershell
python tools/generate_student.py module_4/lessons/lesson_33_rest_api_design/note_lesson_33_rest.ipynb
```

## Якщо щось не працює

| Що бачиш | Причина | Що зробити |
|---|---|---|
| Змінив клітинку з ендпоінтом, а відповідь стара | FastAPI запам'ятав першу версію функції для цієї адреси | перезапусти ядро ноутбука і виконай клітинки зверху вниз |
| `ConnectionError` / `Connection refused` | сервер не запущено або інший порт | у ноутбуці виконай клітинку «Підготовка»; у терміналі перевір, що `uvicorn` працює і `BASE` має той самий порт (8033 у ноутбуці, 8000 з файлу) |
| `[Errno 98] Address already in use` / `WinError 10048` | порт зайнятий попереднім сервером | зупини старий сервер (`Ctrl+C`) або запусти на іншому порту: `uvicorn stations_api:app --port 8001` |
| `404 {"detail": "Not Found"}` | немає такої адреси: одруківка або клітинку з ендпоінтом не виконано | звір адресу з декоратором; відкрий `/docs` — там перелік усіх адрес |
| `404 {"detail": "Станцію не знайдено"}` | адреса правильна, але такого id немає в базі | перевір id у `GET /stations` |
| `405 Method Not Allowed` | адреса є, метод не той | наприклад, відкрив у браузері адресу, яка чекає `POST` |
| `422` на `POST` | тіло не відповідає формі або надіслано `data=` замість `json=` | прочитай `detail`: там назва поля і що з ним не так |
| `409` на `POST /stations` | станція з таким id уже є з минулого запуску | видали її `DELETE`-запитом або скинь базу (розділ «База даних») |
| `500 Internal Server Error` | помилка в коді ендпоінта | дивись трасування у вікні сервера (у ноутбуці — під клітинкою «Підготовка») |
| `502` на `/summary` | не відповів чужий API або немає інтернету | перевір інтернет і спробуй ще раз |
| Карта в розділі 2.8 порожня або не з'явилась | `plotly` не зміг показати графік у цьому середовищі | у Jupyter онови сторінку; у PyCharm відкрий ноутбук у браузері (`jupyter notebook`) або заміни `figure.show()` на `figure.write_html("map.html")` і відкрий файл |
| `429` від CoinGecko чи GitHub | перевищено ліміт запитів | зачекай хвилину (GitHub — до години); у класі за одним Wi-Fi ліміт спільний на всіх |
| У PowerShell `curl` лається на параметри | `curl` там — псевдонім `Invoke-WebRequest` | пиши `curl.exe` |
| Кирилиця у відповіді виглядає як `К…` або «кракозябри» | термінал показує сирий JSON або має іншу кодову сторінку | дивись відповідь у браузері, на `/docs` або через `requests` |
| `sqlite3.OperationalError: no such table` | порожній або пошкоджений `meteo_lesson.db` | видали `meteo_lesson.db` і запусти знову |
| У Colab не завантажилась база | файл `meteo_snapshot/meteo.db` ще не опубліковано в репозиторії | перевір, що він є на GitHub у гілці `main` |

## Поглиблення

Після основного уроку:

- сторінка «Поглиблення: як проєктувати API» в книзі (`docs/modules/m4/lesson_33_deep.md`);
- ноутбук `note_lesson_33_rest_deep_student.ipynb`;
- презентація `Як проєктують API.html`;
- повний метеосервіс і карта погоди в Docker:

  ```powershell
  docker compose up --build
  ```

  API і Swagger — <http://localhost:8032/docs>, карта — <http://localhost:8501>.

# news_hub — урок 38: перший API на FastAPI

`news_hub` — новинний агрегатор, наскрізний проєкт FastAPI-гілки курсу. Кожен урок бере проєкт попереднього і додає один шар. У цій версії перевірені новини з уроку 37 стають **HTTP API**: їх можна зібрати, прочитати з фільтрами, порахувати й видалити через `/docs`, Postman або будь-який HTTP-клієнт.

Код цієї папки збігається з кроком 2 книги [FastAPI News Hub](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/).

| Урок | Версія `news_hub` |
|---|---|
| [37](../../lesson_37_typing_pydantic/news_hub/README.md) | типізований парсер, `NewsItem` на Pydantic |
| **38** | **FastAPI: `GET /api/news`, `POST /api/scrape`, `/docs`, Postman** ← ти тут |
| [39](../../lesson_39_fastapi_sqlalchemy/news_hub/README.md) | SQLAlchemy: новини в базі, повний CRUD, Alembic |
| [40](../../lesson_40_middleware_redis/news_hub/README.md) | middleware, кеш і rate limit на Redis, фоновий збір |
| [42](../../lesson_42_api_testing/news_hub/README.md) | тести: unit / integration, фікстури, моки, покриття |
| [43](../../lesson_43_ai_dev_tools/news_hub/README.md) | Claude Code у проєкті, друге джерело — RSS |
| [44](../../lesson_44_llm_api/news_hub/README.md) | LLM: підсумок, тема, тональність |
| [47](../../lesson_47_security_advanced/news_hub/README.md) | безпека: JWT для адміна, захист від SSRF, підписані webhook |
| [48](../../lesson_48_telegram_bot/news_hub/README.md) | Telegram-бот |
| [49](../../../../module_5/lessons/lesson_49_docker/news_hub/README.md) | Docker-образ |
| [50](../../../../module_5/lessons/lesson_50_compose_deploy/news_hub/README.md) | Compose: nginx, PostgreSQL, Redis, міграції |
| [51](../../../../module_5/lessons/lesson_51_ci_cd/news_hub/README.md) | CI/CD на GitHub Actions |

## Що додає ця версія

- **FastAPI-застосунок** `news_hub/api.py`: 6 ендпоінтів, відповідь — та сама модель `NewsItem` з уроку 37.
- **`POST /api/scrape`** — збір новин: з сайту (`"source": "live"`, сторінки одночасно або по черзі) або зі знімка (`"source": "snapshot"`, мережа не потрібна). Чужі сайти в `pages` → `422`.
- **`NewsStore`** — сховище в пам'яті процесу. Ендпоінти отримують його через `Depends`, а створює його `lifespan`. Після перезапуску сервера сховище порожнє — це виправить урок 39.
- **Скрапер на `aiohttp`** — `scrape_all_async` (усі сторінки разом, `asyncio.gather`) і `scrape_sequential` (по черзі). У звіті — час кожної сторінки.
- **Опис API** — кожен ендпоінт має `summary` і `description`, тож `/docs` пояснює, що робить запит, які параметри приймає й які помилки повертає.
- **Postman-колекція** — 7 запитів з автоматичними перевірками.

## Що змінилось порівняно з попереднім уроком

Порівняння з [`news_hub` уроку 37](../../lesson_37_typing_pydantic/news_hub/README.md) (`parser.py`, `models.py`, `snapshot.py` не змінились):

| Файл | Зміна |
|---|---|
| `news_hub/api.py` | **новий**: FastAPI-застосунок, `lifespan`, залежності `get_store` / `get_scrapers`, моделі `ScrapeRequest`, `ScrapeReport`, `Stats`, 6 ендпоінтів |
| `news_hub/store.py` | **новий**: `NewsStore` — `add_many`, `find`, `count`, `stats`, `clear`; новина з тим самим `url` не дублюється |
| `news_hub/scraper.py` | **новий**: завантаження сторінок rbc.ua через `aiohttp`, `PageResult`, `ScrapeOutcome` |
| `postman/news_hub.postman_collection.json` | **новий**: 7 запитів з перевірками |
| `tests/test_api.py` | **новий**: 11 тестів API через `TestClient` (разом 23) |
| `requirements.txt` | + `fastapi`, `uvicorn[standard]`, `aiohttp`, `httpx`, `httpx2` |

## Карта коду

| Файл | Роль |
|---|---|
| `news_hub/parser.py` | `RawNews` і `parse_rbc_news`: HTML стрічки → `list[RawNews]` |
| `news_hub/models.py` | `NewsItem`, `validate_news` — перевірка новин (з уроку 37) |
| `news_hub/snapshot.py` | `load_snapshot()`: знімок стрічки → `list[RawNews]` |
| `news_hub/scraper.py` | Сторінки rbc.ua через `aiohttp`: разом або по черзі, звіт по кожній сторінці |
| `news_hub/store.py` | `NewsStore` — новини в пам'яті процесу |
| `news_hub/api.py` | FastAPI: `/health`, `/api/news`, `/api/news/count`, `/api/news/stats`, `POST /api/scrape`, `DELETE /api/news` |
| `data/rbc_news_snapshot.json` | Знімок стрічки — 168 новин |
| `postman/news_hub.postman_collection.json` | Колекція Postman: 7 запитів з перевірками |
| `examples/` | `before_dict.py` / `after_typed.py` — що бачить `mypy` (з уроку 37) |
| `tests/` | `test_models.py`, `test_parser.py`, `test_api.py` |
| `requirements.txt`, `pytest.ini` | Залежності й налаштування pytest |

## Книга

Крок 2 «Перший API на FastAPI» у книзі FastAPI News Hub:

- [Огляд кроку](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/) — проблема, ідея, архітектура «було → стало»
- [FastAPI над `NewsItem`](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/fastapi_app/)
- [`Depends` і `lifespan`](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/depends_and_lifespan/)
- [`POST /api/scrape`](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/scrape_endpoint/)
- [OpenAPI і Postman](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/openapi_and_postman/)
- [Async чи blocking: виміри](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/async_measurements/)
- [Контрольна точка](https://nikoriakviktor.github.io/news_hub/tutorials/02_fastapi_basics/checkpoint/) — практика й самоперевірка

Теорія — [Частина III. Ядро FastAPI](https://nikoriakviktor.github.io/news_hub/03_fastapi_core/):

- [Маршрути і валідація](https://nikoriakviktor.github.io/news_hub/03_fastapi_core/routes_and_validation/)
- [Залежності і `lifespan`](https://nikoriakviktor.github.io/news_hub/03_fastapi_core/dependencies/)
- [OpenAPI](https://nikoriakviktor.github.io/news_hub/03_fastapi_core/openapi/)

і [Частина IV. Async і конкурентність](https://nikoriakviktor.github.io/news_hub/04_async/):

- [Три типи ендпоінтів](https://nikoriakviktor.github.io/news_hub/04_async/endpoint_types/)
- [Блокуючий код](https://nikoriakviktor.github.io/news_hub/04_async/blocking_code/)
- [Паралельні запити](https://nikoriakviktor.github.io/news_hub/04_async/concurrency_patterns/)

Сторінка уроку в книзі курсу — [урок 38](../../../../docs/modules/m4/lesson_38.md).

## Запуск крок за кроком

Потрібен Python 3.11 або новіший (FastAPI 0.166+).

**1. Перейди в папку проєкту** (з кореня репозиторію):

```bash
cd module_4/lessons/lesson_38_fastapi_basics/news_hub
```

**2. Створи віртуальне середовище.** Windows PowerShell:

```powershell
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

**3. Увімкни його.** Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**4. Встанови залежності:**

```bash
pip install -r requirements.txt
```

**5. Запусти сервер** (змінні середовища в цій версії не потрібні):

```bash
uvicorn news_hub.api:app --reload
```

Сервер слухає `http://127.0.0.1:8000`. Зупинити — `Ctrl+C`. Новини живуть у пам'яті: після зупинки їх немає.

## Що відкрити

### http://127.0.0.1:8000/docs — Swagger UI

Кожен ендпоінт: **Try it out** → заповни параметри чи тіло → **Execute**. Swagger покаже команду `curl`, URL, код і тіло відповіді. Пройди запити в такому порядку:

1. **`GET /health`** → `200`, `{"status": "ok"}`.
2. **`GET /api/news/count`** → `{"count": 0}`: сховище поки порожнє.
3. **`POST /api/scrape`** з тілом — зібрати новини зі знімка, мережа не потрібна:

    ```json
    {"source": "snapshot"}
    ```

    У відповіді `news_found: 168`, `news_valid: 168`, `news_saved: 168`. Виконай ще раз — `news_saved: 0`: новини з тим самим `url` не дублюються.

4. **`GET /api/news`** з `lang` = `uk` і `limit` = `5` — п'ять новин українською. Друга сторінка по 20 новин — `skip` = `20`, `limit` = `20`. Є ще фільтри `category` (`Новини`, `Економіка`, …) і `source` (`rbc.ua`, …).
5. **`GET /api/news/stats`** — скільки новин у кожній категорії, мові й джерелі.
6. **Помилки перевірки:** `GET /api/news` з `lang` = `en` → `422`. `POST /api/scrape` з тілом нижче → `422` з поясненням у `detail`:

    ```json
    {"pages": ["https://example.com/"]}
    ```

7. **Живий збір** (потрібен доступ до `www.rbc.ua`) — `POST /api/scrape` з тілом `{}` або:

    ```json
    {"mode": "sequential"}
    ```

    У `pages` відповіді — час кожної сторінки й помилка, якщо сторінка не завантажилась. Порівняй `total_time` для `async` і `sequential`.

8. **`DELETE /api/news`** → `{"deleted": …}` — очистити сховище.

### Інші адреси

- http://127.0.0.1:8000/redoc — ReDoc: той самий опис API, зручний для читання.
- http://127.0.0.1:8000/openapi.json — сам опис у форматі OpenAPI 3.1: з нього генерують клієнтів, його імпортує Postman.
- http://127.0.0.1:8000/health — перевірка, що сервер працює.

### Postman

**Import** → файл `postman/news_hub.postman_collection.json` → **Run collection**. 7 запитів пройдуть по черзі, у кожного є вкладка **Tests** з перевірками. Змінна колекції `baseUrl` = `http://127.0.0.1:8000`.

Без Postman ту саму колекцію запускає newman (потрібен Node.js):

```bash
npx newman run postman/news_hub.postman_collection.json
```

## Тести і типи

Усі тести (очікується `23 passed`). Сервер для них не потрібен: `TestClient` викликає застосунок напряму, а мережу підміняють:

```bash
pytest -q
```

Перевірка типів пакета (очікується `Success: no issues found in 7 source files`):

```bash
mypy --strict news_hub
```

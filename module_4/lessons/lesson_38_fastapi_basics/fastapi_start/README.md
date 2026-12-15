# fastapi_start — FastAPI з нуля, крок за кроком

Найпростіший вхід у FastAPI: API нотаток без бази даних і без скрапінгу. Починаємо з одного рядка «Привіт» і на кожному кроці додаємо **одну** нову річ. Після кроку 12 у тебе вийде маленький, але справжній проєкт — з тією самою будовою, що й [`news_hub`](../news_hub/README.md).

Кожен крок — окремий файл, який можна запустити. Відкрий файл кроку: угорі в docstring написано, **що нового**, як запустити і що спробувати.

## Кроки

| Крок | Файл | Що нового | Ендпоінти |
|---|---|---|---|
| 1 | `step_01_hello.py` | `FastAPI()`, перший ендпоінт, `/docs` | `GET /` |
| 2 | `step_02_more_endpoints.py` | кілька ендпоінтів, дані в словнику, список → JSON | `GET /`, `GET /about`, `GET /notes` |
| 3 | `step_03_path_params.py` | параметр шляху `/notes/{note_id}`, `int` → 422 на `abc` | `GET /notes/{note_id}` |
| 4 | `step_04_not_found.py` | `HTTPException` → 404 | ті самі |
| 5 | `step_05_query_params.py` | параметри запиту `?search=&done=&limit=` | `GET /notes?…` |
| 6 | `step_06_create.py` | `POST`, тіло JSON, модель `NoteCreate`, статус 201 | `POST /notes` |
| 7 | `step_07_response_model.py` | `response_model`: що сервер обіцяє повернути | ті самі |
| 8 | `step_08_crud.py` | `PATCH`, `DELETE`, 204, спільна функція `find_note` | `PATCH /notes/{id}`, `DELETE /notes/{id}` |
| 9 | `step_09_validation_docs.py` | `Field`, `Query(ge=, le=)`, `summary`, `tags`, опис API | `GET /health` |
| 10 | `step_10_depends.py` | **залежності** `Depends`: спільна пагінація і `get_note_or_404` | `GET /done` |
| 11 | `step_11_depends_chain.py` | **ланцюжок залежностей**: що від чого залежить, `yield`, кеш, підміна в тестах | `GET /events` |
| 12 | `step_12_project/notes_app/` | ті самі ендпоінти, розкладені на файли: `main`, `schemas`, `storage`, `dependencies` | ті самі |

```text
step 1      step 2-5           step 6-8               step 9           step 10-11          step 12
GET /   →   читати дані   →   створити, змінити,  →  правила і   →   залежності:     →   окремі файли:
            (шлях, ?query)    видалити (CRUD)        документація     що від чого         main / schemas /
                                                                      залежить            storage / dependencies
```

## Підготовка (один раз)

Потрібен Python 3.10 або новіший.

**1. Перейди в папку** (з кореня репозиторію):

```bash
cd module_4/lessons/lesson_38_fastapi_basics/fastapi_start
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

## Як запускати кожен крок

Команда завжди однакова: `uvicorn <файл без .py>:app --reload`. Наприклад, крок 1:

```bash
uvicorn step_01_hello:app --reload
```

Відкрий http://127.0.0.1:8000/ і http://127.0.0.1:8000/docs. Зупинити сервер — `Ctrl+C`, потім запускаєш наступний крок.

`--reload` перезапускає сервер, коли ти зберігаєш файл: змінюй код і одразу дивись результат.

## Що спробувати на кожному кроці

### Крок 1. Привіт, FastAPI

```bash
uvicorn step_01_hello:app --reload
```

- http://127.0.0.1:8000/ → `{"message": "Привіт, FastAPI!"}`
- http://127.0.0.1:8000/docs → сторінка з одним ендпоінтом. **Try it out → Execute**.

Головне: функція + декоратор `@app.get("/")` = ендпоінт. Повернула словник — клієнт отримав JSON.

### Крок 2. Кілька ендпоінтів

```bash
uvicorn step_02_more_endpoints:app --reload
```

- http://127.0.0.1:8000/notes → масив із трьох нотаток
- http://127.0.0.1:8000/nothing → `404 {"detail": "Not Found"}` — такої адреси немає, FastAPI відповів сам

### Крок 3. Параметр шляху

```bash
uvicorn step_03_path_params:app --reload
```

- http://127.0.0.1:8000/notes/2 → нотатка 2
- http://127.0.0.1:8000/notes/abc → `422`: `note_id: int`, а `abc` — не число. Твоя функція навіть не викликалась.
- http://127.0.0.1:8000/notes/99 → `null`. Помилки немає, а мала б бути — наступний крок.

### Крок 4. 404 — «не знайдено»

```bash
uvicorn step_04_not_found:app --reload
```

- http://127.0.0.1:8000/notes/99 → `404 {"detail": "Нотатку 99 не знайдено"}`

| Код | Значення |
|---|---|
| 200 | усе добре |
| 201 | створено (крок 6) |
| 204 | успіх, тіла немає (крок 8) |
| 404 | такого немає |
| 422 | запит неправильний: не той тип, немає поля, порушене правило |

### Крок 5. Параметри запиту

```bash
uvicorn step_05_query_params:app --reload
```

- http://127.0.0.1:8000/notes?search=молоко → одна нотатка
- http://127.0.0.1:8000/notes?done=true → лише виконані
- http://127.0.0.1:8000/notes?limit=abc → `422`

Правило: параметр функції є в шляху (`{note_id}`) → береться зі шляху; немає в шляху → з рядка запиту після `?`.

### Крок 6. Створити нотатку (POST)

```bash
uvicorn step_06_create:app --reload
```

У `/docs` → **POST /notes → Try it out**, тіло:

```json
{"title": "Прочитати книгу"}
```

→ `201 {"id": 4, "title": "Прочитати книгу", "done": false}`. Тіло `{}` → `422 Field required`.

Правило: параметр-модель Pydantic (`note: NoteCreate`) → береться з тіла запиту.

### Крок 7. Модель відповіді

```bash
uvicorn step_07_response_model:app --reload
```

- http://127.0.0.1:8000/notes/1 → без поля `secret`, хоча у словнику воно є: `response_model=Note` віддає лише поля моделі.
- `/docs` → унизу розділ **Schemas**: `Note`, `NoteCreate`.

### Крок 8. Змінити і видалити (CRUD)

```bash
uvicorn step_08_crud:app --reload
```

У `/docs`:

1. **PATCH /notes/1**, тіло `{"done": true}` → змінилось лише `done`.
2. **DELETE /notes/1** → `204`.
3. **GET /notes/1** → `404`.

### Крок 9. Правила і документація

```bash
uvicorn step_09_validation_docs:app --reload
```

- **POST /notes** з тілом `{"title": ""}` → `422 String should have at least 1 character`
- http://127.0.0.1:8000/notes?limit=0 → `422`
- `/docs` → ендпоінти згруповані (`notes`, `system`), у кожного короткий заголовок і опис.

### Крок 10. Залежності: спільний код для ендпоінтів

```bash
uvicorn step_10_depends:app --reload
```

**Проблема кроку 9.** `limit: int = Query(10, ge=1, le=100)` треба переписувати в кожному списку, а `find_note(note_id)` — викликати вручну в кожному ендпоінті з `{note_id}`. Забув в одному місці — там немає 404.

**Рішення — залежність.** Це звичайна функція. Ендпоінт каже FastAPI: «перш ніж викликати мене, виклич цю функцію і дай мені її результат».

```python
def get_note_or_404(note_id: int) -> dict:
    if note_id not in NOTES:
        raise HTTPException(status_code=404, detail=f"Нотатку {note_id} не знайдено")
    return NOTES[note_id]

@app.get("/notes/{note_id}")
def get_note(note: Annotated[dict, Depends(get_note_or_404)]):
    return note          # нотатка вже знайдена
```

Як читати `Annotated[dict, Depends(get_note_or_404)]`: тип результату — `dict`, а отримати його — викликавши `get_note_or_404`.

Хто від чого залежить:

```text
GET    /notes          ← pagination       ← skip, limit   (рядок запиту)
GET    /done           ← pagination       ← skip, limit   (рядок запиту)
GET    /notes/{id}     ← get_note_or_404  ← note_id       (шлях)
PATCH  /notes/{id}     ← get_note_or_404  ← note_id       (шлях)   + тіло NoteUpdate
DELETE /notes/{id}     ← get_note_or_404  ← note_id       (шлях)
```

Що спробувати:

- http://127.0.0.1:8000/done?limit=0 → `422`: правило з `pagination` працює в обох списках, описане один раз.
- http://127.0.0.1:8000/notes/99 → `404` від `get_note_or_404`; сам ендпоінт навіть не викликався.
- `/docs` → у `GET /notes` є параметри `skip` і `limit`, хоча у функції `list_notes` їх немає: FastAPI бере параметри залежності і додає їх до ендпоінта.

Правило: параметри залежності FastAPI заповнює так само, як параметри ендпоінта — зі шляху, з рядка запиту, з тіла.

### Крок 11. Ланцюжок залежностей: що від чого залежить

```bash
uvicorn step_11_depends_chain:app --reload
```

**Проблема кроку 10.** `get_note_or_404` бере нотатки з глобальної змінної `NOTES`. Захочемо базу даних або в тесті підставити інші дані — доведеться правити кожну функцію.

**Рішення.** Сховище теж видає залежність — `get_storage`. А `get_note_or_404` сама залежить від `get_storage`:

```text
get_note (ендпоінт)
└── note     ← get_note_or_404
               ├── note_id  ← шлях /notes/{note_id}
               └── storage  ← get_storage   (відкрити → yield → закрити)
```

```mermaid
flowchart BT
    path["note_id зі шляху"] --> g404["get_note_or_404"]
    gs["get_storage<br/>(yield)"] --> g404
    g404 --> get["GET /notes/{id}"]
    g404 --> patch["PATCH /notes/{id}"]
    g404 --> del["DELETE /notes/{id}"]
    gs --> del
    gs --> list["GET /notes"]
```

FastAPI розв'язує ланцюжок сам, від найглибшої залежності до ендпоінта. Порядок для `GET /notes/1` (він же — у консолі uvicorn і на http://127.0.0.1:8000/events):

| # | Що викликається | Чому тут |
|---|---|---|
| 1 | `get_storage: відкрили` | найглибша залежність — першою, код до `yield` |
| 2 | `get_note_or_404` | отримала `storage`, знайшла нотатку |
| 3 | `ендпоінт get_note` | отримав готову нотатку |
| 4 | `get_storage: закрили` | код після `yield` — коли ендпоінт завершився |

Для `GET /notes/99` рядка 3 немає: `get_note_or_404` кинула 404, ендпоінт не викликався. Але «закрили» все одно є — бо `yield` стоїть у `try/finally`.

Що ще показує цей крок:

| Що | Де в коді | Навіщо |
|---|---|---|
| `yield` замість `return` | `get_storage` | «відкрити → віддати → закрити»; в уроці 39 так відкриватимемо і закриватимемо сесію бази |
| кеш у межах запиту | `delete_note` | `get_storage` потрібна двічі (для `get_note_or_404` і для ендпоінта), але викликається один раз |
| підміна в тестах | `tests/test_steps.py` | `app.dependency_overrides[get_storage] = ...` — тест підставляє свої дані, код ендпоінтів не змінюється |

### Крок 12. Справжній проєкт з кількох файлів

Цей крок запускається з його папки:

```bash
cd step_12_project
```

```bash
uvicorn notes_app.main:app --reload
```

```text
step_12_project/
└── notes_app/
    ├── __init__.py
    ├── main.py           HTTP: app і ендпоінти
    ├── schemas.py        моделі: NoteCreate, NoteUpdate, Note
    ├── storage.py        зберігання: NoteStorage + get_storage
    └── dependencies.py   залежності: get_note_or_404, pagination, StorageDep, NoteDep, PageDep
```

Хто кого імпортує:

```mermaid
flowchart LR
    main["main.py<br/>ендпоінти"] --> deps["dependencies.py<br/>get_note_or_404, pagination"]
    main --> schemas["schemas.py<br/>моделі"]
    deps --> storage["storage.py<br/>NoteStorage, get_storage"]
```

Хто від чого залежить під час запиту:

| Ендпоінт | Залежності |
|---|---|
| `GET /health` | — |
| `GET /notes` | `get_storage`, `pagination` |
| `GET /notes/{id}` | `get_note_or_404` ← `get_storage` |
| `POST /notes` | `get_storage` + тіло `NoteCreate` |
| `PATCH /notes/{id}` | `get_note_or_404` ← `get_storage` + тіло `NoteUpdate` |
| `DELETE /notes/{id}` | `get_note_or_404` ← `get_storage` |

Ендпоінти ті самі, що в кроці 9. Змінилось лише, **де** лежить код: кожен файл відповідає за одне, і ендпоінти стали по одному рядку. У уроці 39 ми замінимо `get_storage` на функцію з `yield`, яка відкриває сесію бази, — і жоден ендпоінт не зміниться.

Та сама будова — у [`news_hub`](../news_hub/README.md): `api.py` ↔ `main.py`, `schemas.py` ↔ `schemas.py`, `store.py` ↔ `storage.py`; там залежності `get_store` і `get_scrapers` теж підмінюються в тестах.

## Тести

Сервер для тестів не потрібен: `TestClient` викликає застосунок напряму. З папки `fastapi_start`:

```bash
pytest -q
```

Очікується `19 passed`. Тести в `tests/test_steps.py` перевіряють саме те, що обіцяє кожен крок.

## Далі

Пройшов усі 12 кроків — переходь до [`news_hub`](../news_hub/README.md): там ті самі ідеї (ендпоінти, моделі, `Depends`, `response_model`) на справжніх новинах з rbc.ua.

"""Крок 8. Повний CRUD: змінити і видалити.

Що нового (порівняно з кроком 7):
    - `@app.patch` — змінити частину полів;
    - `@app.delete` — видалити, відповідь 204 без тіла;
    - модель `NoteUpdate` — усі поля необов'язкові;
    - `model_dump(exclude_unset=True)` — лише ті поля, які клієнт реально надіслав;
    - функція `find_note` — спільна перевірка «є така нотатка?» для трьох ендпоінтів.

CRUD = Create · Read · Update · Delete:
    POST   /notes            створити
    GET    /notes            список
    GET    /notes/{id}       одна
    PATCH  /notes/{id}       змінити
    DELETE /notes/{id}       видалити

Запуск:
    uvicorn step_08_crud:app --reload

Як спробувати в /docs:
    PATCH /notes/1  тіло {"done": true}   → title лишився, done став true
    DELETE /notes/1                       → 204
    GET /notes/1                          → 404
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Нотатки")

NOTES = {
    1: {"id": 1, "title": "Купити молоко", "done": False},
    2: {"id": 2, "title": "Вивчити FastAPI", "done": False},
    3: {"id": 3, "title": "Подзвонити мамі", "done": True},
}


class NoteCreate(BaseModel):
    """Вхід для POST: title обов'язковий."""
    title: str
    done: bool = False


class NoteUpdate(BaseModel):
    """Вхід для PATCH: усе необов'язкове — надсилаєш лише те, що міняєш."""
    title: str | None = None
    done: bool | None = None


class Note(BaseModel):
    """Вихід: нотатка, як її бачить клієнт."""
    id: int
    title: str
    done: bool


def find_note(note_id: int) -> dict:
    """Нотатка за id або 404. Одна перевірка замість трьох однакових if."""
    if note_id not in NOTES:
        raise HTTPException(status_code=404, detail=f"Нотатку {note_id} не знайдено")
    return NOTES[note_id]


@app.get("/notes", response_model=list[Note])
def list_notes(search: str = "", done: bool | None = None, limit: int = 10):
    """Нотатки з пошуком, фільтром і обмеженням кількості."""
    result = list(NOTES.values())
    if search:
        result = [n for n in result if search.lower() in n["title"].lower()]
    if done is not None:
        result = [n for n in result if n["done"] == done]
    return result[:limit]


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    """Одна нотатка за її id."""
    return find_note(note_id)


@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate):
    """Створити нотатку."""
    new_id = max(NOTES, default=0) + 1
    NOTES[new_id] = {"id": new_id, **note.model_dump()}
    return NOTES[new_id]


@app.patch("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, changes: NoteUpdate):
    """Змінити нотатку: лише поля, які прийшли в тілі."""
    note = find_note(note_id)
    note.update(changes.model_dump(exclude_unset=True))   # {"done": true} → змінюється лише done
    return note


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    """Видалити нотатку. 204 No Content — успіх без тіла відповіді."""
    find_note(note_id)                   # немає → 404
    del NOTES[note_id]

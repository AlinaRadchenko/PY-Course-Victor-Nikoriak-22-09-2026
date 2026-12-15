"""Тести до кожного кроку: перевіряють саме те, що обіцяє docstring кроку.

Запуск (з папки fastapi_start):
    pytest -q

TestClient викликає застосунок напряму — сервер uvicorn для тестів не потрібен.
"""
import importlib

import pytest
from fastapi.testclient import TestClient


def client_for(module_name: str) -> TestClient:
    """Свіжий застосунок кроку: reload скидає словник NOTES до початкового стану."""
    module = importlib.reload(importlib.import_module(module_name))
    return TestClient(module.app)


# --- Крок 1 ---------------------------------------------------------------

def test_step_01_hello() -> None:
    c = client_for("step_01_hello")
    assert c.get("/").json() == {"message": "Привіт, FastAPI!"}
    assert c.get("/docs").status_code == 200


# --- Крок 2 ---------------------------------------------------------------

def test_step_02_more_endpoints() -> None:
    c = client_for("step_02_more_endpoints")
    assert c.get("/about").json()["notes_count"] == 3
    assert len(c.get("/notes").json()) == 3
    assert c.get("/nothing").status_code == 404


# --- Крок 3 ---------------------------------------------------------------

def test_step_03_path_params() -> None:
    c = client_for("step_03_path_params")
    assert c.get("/notes/2").json()["title"] == "Вивчити FastAPI"
    assert c.get("/notes/abc").status_code == 422
    assert c.get("/notes/99").json() is None              # ще без 404 — це виправить крок 4


# --- Крок 4 ---------------------------------------------------------------

def test_step_04_not_found() -> None:
    c = client_for("step_04_not_found")
    response = c.get("/notes/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "Нотатку 99 не знайдено"}


# --- Крок 5 ---------------------------------------------------------------

@pytest.mark.parametrize(("query", "count"), [("", 3), ("?search=молоко", 1), ("?done=true", 1), ("?limit=2", 2)])
def test_step_05_query_params(query: str, count: int) -> None:
    c = client_for("step_05_query_params")
    assert len(c.get("/notes" + query).json()) == count


def test_step_05_bad_limit() -> None:
    c = client_for("step_05_query_params")
    assert c.get("/notes?limit=abc").status_code == 422


# --- Крок 6 ---------------------------------------------------------------

def test_step_06_create() -> None:
    c = client_for("step_06_create")
    response = c.post("/notes", json={"title": "Прочитати книгу"})
    assert response.status_code == 201
    assert response.json() == {"id": 4, "title": "Прочитати книгу", "done": False}
    assert c.post("/notes", json={}).status_code == 422


# --- Крок 7 ---------------------------------------------------------------

def test_step_07_response_model_hides_secret() -> None:
    c = client_for("step_07_response_model")
    assert c.get("/notes/1").json() == {"id": 1, "title": "Купити молоко", "done": False}
    assert "secret" not in c.post("/notes", json={"title": "Нова"}).json()


# --- Крок 8 ---------------------------------------------------------------

def test_step_08_crud() -> None:
    c = client_for("step_08_crud")
    assert c.patch("/notes/1", json={"done": True}).json() == {"id": 1, "title": "Купити молоко", "done": True}
    assert c.delete("/notes/1").status_code == 204
    assert c.get("/notes/1").status_code == 404
    assert c.delete("/notes/1").status_code == 404


# --- Крок 9 ---------------------------------------------------------------

def test_step_09_validation() -> None:
    c = client_for("step_09_validation_docs")
    assert c.post("/notes", json={"title": ""}).status_code == 422
    assert c.get("/notes?limit=0").status_code == 422
    tags = {t for path in c.get("/openapi.json").json()["paths"].values() for op in path.values() for t in op["tags"]}
    assert tags == {"notes", "system"}


# --- Крок 10 --------------------------------------------------------------

def test_step_10_depends_pagination_and_404() -> None:
    c = client_for("step_10_depends")
    assert len(c.get("/notes?limit=2").json()) == 2
    assert c.get("/done?limit=0").status_code == 422          # правило з pagination працює і тут
    assert c.get("/notes/99").json() == {"detail": "Нотатку 99 не знайдено"}
    params = [p["name"] for p in c.get("/openapi.json").json()["paths"]["/notes"]["get"]["parameters"]]
    assert {"skip", "limit"} <= set(params)                   # параметри залежності «піднялись» у /docs


# --- Крок 11 --------------------------------------------------------------

def test_step_11_chain_order() -> None:
    c = client_for("step_11_depends_chain")
    c.get("/notes/1")
    assert c.get("/events").json() == [
        "get_storage: відкрили", "get_note_or_404", "ендпоінт get_note", "get_storage: закрили",
    ]


def test_step_11_teardown_after_404() -> None:
    c = client_for("step_11_depends_chain")
    assert c.get("/notes/99").status_code == 404
    assert c.get("/events").json() == ["get_storage: відкрили", "get_note_or_404", "get_storage: закрили"]


def test_step_11_cached_once_per_request() -> None:
    c = client_for("step_11_depends_chain")
    assert c.delete("/notes/1").status_code == 204
    assert c.get("/events").json().count("get_storage: відкрили") == 1   # потрібна двічі, викликана раз


def test_step_11_override_in_tests() -> None:
    module = importlib.reload(importlib.import_module("step_11_depends_chain"))
    module.app.dependency_overrides[module.get_storage] = lambda: {7: {"id": 7, "title": "Тестова", "done": False}}
    c = TestClient(module.app)
    assert c.get("/notes").json() == [{"id": 7, "title": "Тестова", "done": False}]
    assert c.get("/notes/1").status_code == 404               # справжніх нотаток тест не бачить


# --- Крок 12 --------------------------------------------------------------

def test_step_12_project() -> None:
    from notes_app.main import app
    from notes_app.storage import NoteStorage, get_storage

    fresh = NoteStorage()                                  # чисте сховище для тесту
    app.dependency_overrides[get_storage] = lambda: fresh
    try:
        c = TestClient(app)
        created = c.post("/notes", json={"title": "Тест"}).json()
        assert created == {"id": 4, "title": "Тест", "done": False}
        assert c.patch("/notes/4", json={"title": "Тест 2"}).json()["title"] == "Тест 2"
        assert [n["id"] for n in c.get("/notes?skip=1&limit=2").json()] == [2, 3]
        assert c.delete("/notes/4").status_code == 204
        assert c.get("/notes/4").status_code == 404
        assert c.get("/health").json() == {"status": "ok"}
    finally:
        app.dependency_overrides.clear()

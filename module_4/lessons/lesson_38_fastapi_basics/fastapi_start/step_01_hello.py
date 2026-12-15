"""Крок 1. Привіт, FastAPI!

Що нового:
    - створюємо застосунок `app = FastAPI()`;
    - перший ендпоінт: функція + декоратор `@app.get("/")`;
    - функція повертає словник — FastAPI сам робить з нього JSON.

Запуск (з папки fastapi_start):
    uvicorn step_01_hello:app --reload

Що відкрити:
    http://127.0.0.1:8000/       → {"message": "Привіт, FastAPI!"}
    http://127.0.0.1:8000/docs   → документація, яку ти не писав
"""
from fastapi import FastAPI

# Застосунок. Саме його запускає uvicorn: `step_01_hello:app` = «файл step_01_hello.py, змінна app».
app = FastAPI()


# Декоратор = метод HTTP (GET) + адреса ("/").
# Коли хтось відкриє GET /, FastAPI викличе функцію нижче.
@app.get("/")
def hello():
    """Привітання. Docstring функції FastAPI показує в /docs як опис ендпоінта."""
    return {"message": "Привіт, FastAPI!"}

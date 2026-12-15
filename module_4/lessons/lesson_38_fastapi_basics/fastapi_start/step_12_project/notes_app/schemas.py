"""Моделі запитів і відповідей: яким має бути вхід і що отримає клієнт.

Той самий код, що в кроці 9, — лише винесений в окремий файл.
"""
from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    """Вхід для POST /notes."""
    title: str = Field(min_length=1, max_length=100, description="текст нотатки", examples=["Купити хліб"])
    done: bool = Field(False, description="чи виконано")


class NoteUpdate(BaseModel):
    """Вхід для PATCH /notes/{id}: надсилаєш лише те, що міняєш."""
    title: str | None = Field(None, min_length=1, max_length=100)
    done: bool | None = None


class Note(BaseModel):
    """Вихід: нотатка, як її бачить клієнт."""
    id: int = Field(description="номер нотатки, дає сервер", examples=[1])
    title: str = Field(description="текст нотатки", examples=["Купити молоко"])
    done: bool = Field(description="чи виконано", examples=[False])

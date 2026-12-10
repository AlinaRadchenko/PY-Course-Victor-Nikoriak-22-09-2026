# CrispyNotes — Django Templates + Crispy Forms

> Цей туторіал проводить тебе через **еволюцію Django-форм**:
> HTML вручну → widget attrs → FormHelper + Layout.
>
> Проєкт — **менеджер нотаток з SaaS Dashboard**: модель `Note` з уроків 34 і 35 (з `is_pinned` і `priority`), розширена записниками, тегами й власником,
> а рендеринг форм переведений на `django-crispy-forms`.
> Django-книга: [крок 4 «Шаблони і форми»](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/) маршруту [Zero to Hero](https://nikoriakviktor.github.io/notes_chat_app/tutorials/).
> Три рівні рендерингу форм — від `{{ form.as_p }}` до `{% crispy form %}` — показують **чому** crispy.

---

## Коротко про проєкт

Урок 35, рефакторинг 2 з 2: [`django_bootstrap_project`](../django_bootstrap_project/) (рефакторинг 1) стає
менеджером нотаток з dashboard, входом і crispy-формами. Цей самий проєкт ростиме далі: REST API (урок 36),
безпека (41), архітектура (45), чат (46), Docker (50), CI (51).
Розбір уроку: [урок 35 у книзі курсу](https://nikoriakviktor.github.io/PY-Course-Victor-Nikoriak-22-09-2026/modules/m4/lesson_35/).
Запуск — [Крок 0](#крок-0--запуск), що відкрити — [таблиця під ним](#що-дивитись-у-браузері),
усі файли — [Структура файлів](#структура-файлів).

### Що змінилось порівняно з django_bootstrap_project

| Що | `django_bootstrap_project` | `crispy_notes_project` | Навіщо |
|---|---|---|---|
| Рендер форм | Bootstrap-класи у `widgets`, поля в шаблоні вручну | `FormHelper` + `Layout` у `forms.py`, у шаблоні — `{% crispy form %}` | розмітка форми — в одному місці, Python-кодом |
| Шаблони | `base.html` + сторінки | 3 рівні: `templates/base.html` → `layouts/dashboard.html` (sidebar, topbar) → сторінки; `components/` (пагінація, порожній стан, модальне вікно) | спільне пишемо один раз, сторінка містить лише своє |
| Sidebar | — | `context_processors.sidebar_context` — записники, теги й лічильники списків у кожному шаблоні | не дублювати той самий запит у кожному view |
| Користувачі | лише адмін | `/register/`, вхід `/accounts/login/`, `@login_required` на всіх сторінках, кожен бачить лише свої записи | нотатки приватні |
| Модель | `Note` (`title`, `content`) | `Note` з `user`, `notebook`, `tags`, `priority`, `is_pinned`; `Notebook`, `Tag`, `Reminder`, `TodoList`/`TodoItem`, `ShoppingList`/`ShopItem`, `UserProfile` | дані реального застосунку |
| Спільний доступ | — | `shared_with` у списків справ і покупок, форма `ShareForm` | показати список іншому користувачу |
| Шари | ORM у views | `selectors.py` (читання) і `services.py` (зміни), views — тонкі | одне правило доступу для всіх сторінок; на цих шарах у уроці 36 стане API |
| Адмінка | Unfold | стандартна Django admin | фокус уроку — форми сайту |
| Залежності | django-bootstrap5, django-unfold | django-crispy-forms, crispy-bootstrap5 | crispy замість ручного Bootstrap |

### Карта коду

| Файл | Роль |
|---|---|
| `hello_project/settings.py` | `crispy_forms`, `crispy_bootstrap5`, `TEMPLATES.DIRS = templates/`, context processor `sidebar_context`, `LOGIN_URL` / `LOGIN_REDIRECT_URL` |
| `hello_project/urls.py` | `admin/`, `accounts/` (вбудований вхід Django), `hello_app` |
| `hello_app/models.py` | усі моделі застосунку |
| `hello_app/forms.py` | форми з `FormHelper` + `Layout` (`NoteForm`, `NotebookForm`, `TagForm`, `TodoListForm`, `ShoppingListForm`, `ReminderForm`, `ShareForm` …) |
| `hello_app/selectors.py` | читання: `get_user_notes`, `get_note_detail`, `get_user_notebooks` … |
| `hello_app/services.py` | зміни: `create_note`, `update_note`, `toggle_pin_note`, `share_todo_list` … |
| `hello_app/views.py` | сторінки (усі — з `@login_required`, крім реєстрації) |
| `hello_app/context_processors.py` | дані sidebar для кожного шаблону |
| `templates/base.html`, `templates/layouts/dashboard.html`, `templates/components/*` | рівні 1–2 шаблонів і компоненти |
| `templates/registration/login.html`, `register.html` | вхід і реєстрація |
| `hello_app/templates/hello_app/*.html` | сторінки (рівень 3) |
| `hello_app/tests.py` | 6 тестів: вхід, crispy-розмітка, фільтр записників за власником, створення |

### Книга

| Тема | Де читати |
|---|---|
| Урок цілком | [урок 35 у книзі курсу](https://nikoriakviktor.github.io/PY-Course-Victor-Nikoriak-22-09-2026/modules/m4/lesson_35/) |
| Той самий шлях покроково | Django-книга, [крок 4 «Шаблони і форми»](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/): [наслідування шаблонів](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/template_inheritance/), [еволюція форм](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/forms_evolution/), [crispy forms](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/crispy_forms/), [dashboard](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/dashboard_architecture/), [context processor](https://nikoriakviktor.github.io/notes_chat_app/tutorials/04_templates_and_forms/context_processor/) |
| Форми | [Django forms](https://nikoriakviktor.github.io/notes_chat_app/04_forms_and_validation/django_forms_full/) · [Crispy forms](https://nikoriakviktor.github.io/notes_chat_app/04_forms_and_validation/crispy_forms_full/) |
| Шаблони | [Просунуті шаблони](https://nikoriakviktor.github.io/notes_chat_app/05_frontend_and_templates/advanced_templates_full/) |
| Services і selectors | [Services і selectors](https://nikoriakviktor.github.io/notes_chat_app/06_application_architecture/services_selectors_full/) |
| Вхід і `@login_required` | [Основи автентифікації](https://nikoriakviktor.github.io/notes_chat_app/07_auth_and_security/auth_basics_full/) |

---

## Зміст

**Архітектурний фундамент** _(читати перед кодом)_
- [01 · TEMPLATE SOUP — проблема дублювання HTML](#01--template-soup)
- [02 · TEMPLATE INHERITANCE — 3-рівнева ієрархія](#02--template-inheritance)
- [03 · FORMS EVOLUTION — 3 рівні рендерингу](#03--forms-evolution)
- [04 · FORMHELPER + LAYOUT — архітектура crispy](#04--formhelper--layout)
- [05 · DASHBOARD ARCHITECTURE — sidebar, topbar, context](#05--dashboard-architecture)

**Покрокова реалізація**
1. [Крок 0 — Запуск проєкту](#крок-0--запуск)
2. [Крок 1 — Settings: підключення crispy](#крок-1--settings)
3. [Крок 2 — Рівень 1: base.html (HTML-оболонка)](#крок-2--basehtml)
4. [Крок 3 — Рівень 2: layouts/dashboard.html (Sidebar + Topbar)](#крок-3--layoutsdashboardhtml)
5. [Крок 4 — Рівень 3: Сторінки (note_list, note_form...)](#крок-4--сторінки)
6. [Крок 5 — Forms Tier 1: form.as_p (Raw Django)](#крок-5--tier-1-raw)
7. [Крок 6 — Forms Tier 2: Manual Bootstrap HTML](#крок-6--tier-2-manual)
8. [Крок 7 — Forms Tier 3: FormHelper + Layout (Crispy)](#крок-7--tier-3-crispy)
9. [Крок 8 — Sidebar Context Processor](#крок-8--context-processor)
10. [Крок 9 — Components (pagination, empty_state, modal)](#крок-9--components)

**Частина 2 — повна збірка з нуля (увесь код)**
- [С1–С2 — папка, venv, пакети, проєкт](#с1--нова-папка-venv-пакети)
- [С3–С4 — settings.py і urls.py](#с3--hello_projectsettingspy)
- [С5–С7 — моделі, адмінка, selectors і services](#с5--моделі-hello_appmodelspy)
- [С8 — forms.py (ядро уроку)](#с8--форми-hello_appformspy-ядро-уроку)
- [С9–С11 — context processor, views, urls](#с9--context-processor-hello_appcontext_processorspy)
- [С12–С13 — усі шаблони](#с12--шаблони-рівнів-1-і-2-вхід-і-компоненти)
- [С14–С16 — CSS, тести, запуск](#с14--статика-css)

[Структура файлів проєкту](#структура-файлів)

---

## 01 · TEMPLATE SOUP

> **"Template Soup"** — коли шаблони містять повторювані блоки HTML:
> `<nav>`, `<header>`, Bootstrap CDN — скопійовані в кожному файлі.
> При зміні навігації → правиш 20 файлів.

### Проблема: дублювання на рівні шаблонів

```html
<!-- notes_form.html — 80 рядків для 5 полів -->
<div class="mb-3">
  <label for="id_title" class="form-label fw-semibold">
    Заголовок
    <span class="text-danger">*</span>
  </label>
  <input type="text"
         name="title"
         id="id_title"
         class="form-control {% if form.title.errors %}is-invalid{% endif %}"
         autofocus>
  {% if form.title.errors %}
    {% for error in form.title.errors %}
    <div class="invalid-feedback">{{ error }}</div>
    {% endfor %}
  {% endif %}
</div>

<!-- ... повторити для кожного поля ... -->
```

Це **Tier 2** — ручний Bootstrap HTML. Проблеми:

| Проблема | Приклад |
|----------|---------|
| Дублювання | 15 рядків на поле × 6 полів = 90 рядків тільки для форми |
| Зміна класу | Хочеш `form-control-lg` → правиш кожен `<input>` у кожному шаблоні |
| Синхронізація | Додав поле у `models.py` → не забудь оновити шаблон |
| Немає системи | Кожен розробник пише "трошки по-своєму" |

### Рішення: розподіл відповідальності

```
БУЛО (Tier 2):
  forms.py:    поля + widget attrs + validation
  template:    label + input + error + help_text   ← 80 рядків HTML

СТАЛО (Tier 3):
  forms.py:    поля + FormHelper + Layout           ← опис структури Python-кодом
  template:    {% crispy form %}                    ← 1 рядок
```

> **Ключова ідея:** Форма — це **Python об'єкт**. Її структура описується Python-кодом (Layout),
> а не HTML у шаблоні. Шаблон стає тонким — тільки вказує де рендерити.

---

## 02 · TEMPLATE INHERITANCE

> **"Не повторюй HTML — успадковуй."**
> Django дозволяє будувати шаблони як дерево: батько визначає структуру, дитина — контент.

### 3-рівнева ієрархія (SaaS Dashboard паттерн)

```
base.html                          ← Рівень 1: HTML-оболонка
│  Bootstrap CDN, meta, <body>
│  {% block body %}
│
└── layouts/dashboard.html        ← Рівень 2: Макет застосунку
       Sidebar + Topbar
       Django Messages
       {% block content %}
       {% block topbar_title %}
       │
       ├── hello_app/note_list.html       ← Рівень 3: Контент сторінки
       ├── hello_app/note_form.html
       ├── hello_app/notebook_list.html
       └── hello_app/tag_form.html
```

### Як це виглядає в коді

**`base.html`** — тільки HTML-скелет:
```html
<!DOCTYPE html>
<html>
<head>
  <!-- Bootstrap CDN, CSS -->
</head>
<body>
  {% block body %}{% endblock %}   ← весь застосунок тут
</body>
</html>
```

**`layouts/dashboard.html`** — макет (extends base):
```html
{% extends 'base.html' %}
{% block body %}
  <div class="d-flex vh-100">
    <nav><!-- Sidebar --></nav>
    <div class="flex-grow-1">
      <header>{% block topbar_title %}{% endblock %}</header>
      <main>{% block content %}{% endblock %}</main>
    </div>
  </div>
{% endblock %}
```

**`note_list.html`** — сторінка (extends dashboard):
```html
{% extends 'layouts/dashboard.html' %}
{% block topbar_title %}Мої нотатки{% endblock %}
{% block content %}
  <!-- тільки контент, sidebar/topbar вже є з батька -->
{% endblock %}
```

### Потік наслідування

```
Запит /notes/
     │
     ▼
views.note_list()
  └─► render('hello_app/note_list.html', context)
           │
           ▼
      Django Template Engine
           │
      note_list.html extends dashboard.html
           │
      dashboard.html extends base.html
           │
      base.html — кореневий шаблон
           │
           ▼
      Зборка: base → dashboard → note_list → HTML
           │
           ▼
      200 OK  ·  повна HTML сторінка
```

> **Переваги:**
> - Зміна навігації → тільки `dashboard.html`, всі сторінки оновились
> - Нова сторінка → тільки пишеш `{% block content %}`, решта безкоштовно
> - Немає дублювання Bootstrap CDN у кожному файлі

### Порівняння: з наслідуванням vs без

| | Без наслідування | З 3-рівневою ієрархією |
|--|-----------------|----------------------|
| Нова сторінка | Скопіювати весь HTML | 5 рядків `{% extends %}` + content |
| Зміна навігації | Правити всі файли | Тільки `dashboard.html` |
| Bootstrap CDN | Кожен файл | Тільки `base.html` |
| Sidebar | Копіювати у кожен файл | Один раз у `dashboard.html` |

---

## 03 · FORMS EVOLUTION

> Три рівні еволюції форм — від "просто працює" до "красиво і без дублювання".

### Таблиця порівняння

| Tier | Де дивитись | Метод | HTML у шаблоні | Де Bootstrap-класи |
|------|-------------|-------|----------------|--------------------|
| **1 — Raw** | [Крок 5](#крок-5--tier-1-raw) цього README | `{{ form.as_p }}` | ~5 рядків | Ніде (немає стилів) |
| **2 — Manual** | [`django_bootstrap_project/`](../django_bootstrap_project/) | Ручний HTML | ~80 рядків | У шаблоні вручну |
| **3 — Crispy** | **цей проєкт** `/notes/new/` | `{% crispy form %}` | **1 рядок** | У `forms.py` через Layout |

Всі три підходи передають **ту саму** `NoteForm`. Різниця — тільки спосіб рендерингу.

---

### Tier 1: Raw Django — `{{ form.as_p }}`

```python
# views.py — нічого особливого
def note_create_raw(request):
    form = NoteForm(user=request.user)
    return render(request, 'hello_app/note_form_raw.html', {'form': form})
```

```html
<!-- note_form_raw.html -->
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}      ← Django генерує <p><label><input></p> без класів
  <button type="submit">Зберегти</button>
</form>
```

**Що генерується:**
```html
<p>
  <label for="id_title">Заголовок:</label>
  <input type="text" name="title" id="id_title" required>
</p>
```

Жодного `class="form-control"`, жодних Bootstrap-стилів.
Валідація **працює**, але виглядає погано.

> **Коли використовувати:** тільки для debug. Ніколи в production.

---

### Tier 2: Manual Bootstrap HTML

```python
# forms.py — вказуємо Bootstrap-класи через widget attrs
class NoteFormManual(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 8})
        self.fields['priority'].widget.attrs.update({'class': 'form-select'})
        # ... повторити для кожного поля
```

```html
<!-- note_form_manual.html — ~80 рядків HTML для 5 полів -->
<form method="post">
  {% csrf_token %}

  <!-- Поле: title -->
  <div class="mb-3">
    <label for="{{ form.title.id_for_label }}" class="form-label fw-semibold">
      {{ form.title.label }}
      {% if form.title.field.required %}<span class="text-danger">*</span>{% endif %}
    </label>
    <input type="text"
           name="{{ form.title.html_name }}"
           id="{{ form.title.id_for_label }}"
           value="{{ form.title.value|default:'' }}"
           class="form-control {% if form.title.errors %}is-invalid{% endif %}"
           autofocus>
    {% if form.title.errors %}
      {% for error in form.title.errors %}<div class="invalid-feedback">{{ error }}</div>{% endfor %}
    {% endif %}
  </div>

  <!-- ... ще ~60 рядків для priority, notebook, content, tags, is_pinned ... -->
</form>
```

**Проблеми Tier 2:**
- 80 рядків HTML тільки для форми
- При додаванні поля в `models.py` → вручну дописати у шаблон
- При зміні Bootstrap-версії → правити кожен шаблон
- 10 форм у застосунку = 800 рядків дублювання

> **Де цей підхід:** у [`django_bootstrap_project/`](../django_bootstrap_project/) (рефакторинг 1 цього уроку) — саме так там написані форми.
> Це нормальний підхід для невеликих проєктів. Crispy — це upgrade для scale.

---

### Tier 3: Crispy Forms — `{% crispy form %}`

```python
# forms.py — ВСЯ Bootstrap-розмітка описана тут, Python-кодом
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Fieldset, Submit, Field

class NoteForm(forms.ModelForm):
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Fieldset('Основна інформація',
                Field('title', placeholder='Назва нотатки...', autofocus=True),
                Row(Column('priority', css_class='col-md-4'),
                    Column('notebook', css_class='col-md-8')),
            ),
            Fieldset('Зміст нотатки',
                Field('content', rows=8, placeholder='Текст нотатки...'),
            ),
            Submit('submit', 'Зберегти нотатку', css_class='btn btn-primary me-2'),
        )
```

```html
<!-- note_form.html — 1 рядок замість 80 -->
{% load crispy_forms_tags %}
{% crispy form %}
```

**Що генерується автоматично:**
- `<form method="post">` + CSRF токен
- `<div class="mb-3">` для кожного поля
- `<label class="form-label">` з required-зірочкою
- `<input class="form-control">` або `<select class="form-select">`
- `<div class="invalid-feedback">` для помилок
- `<div class="form-text">` для help_text
- `<fieldset>` з `<legend>` для Fieldset
- `<div class="row">` для Row, `<div class="col-md-4">` для Column

---

## 04 · FORMHELPER + LAYOUT

> **FormHelper** — об'єкт, прикріплений до форми, що описує:
> - Атрибути `<form>` тегу (method, action, id, class)
> - Поведінку рендерингу
> - Layout — структуру та порядок полів

### Архітектура FormHelper

```
NoteForm
│
├── fields (Django стандарт)
│   ├── title     CharField
│   ├── content   TextField
│   └── ...
│
└── helper = FormHelper()          ← crispy додає сюди
    ├── form_method = 'post'       ← <form method="post">
    ├── form_id = 'note-form'      ← <form id="note-form">
    ├── form_tag = True            ← рендерити <form>...</form>
    └── layout = Layout(...)       ← структура полів
        ├── Fieldset(...)          ← <fieldset><legend>
        │   ├── Field('title')     ← окреме поле з attrs
        │   └── Row(...)           ← <div class="row">
        │       ├── Column(...)    ← <div class="col-md-4">
        │       └── Column(...)    ← <div class="col-md-8">
        ├── Submit(...)            ← <button type="submit">
        └── HTML('<hr>')           ← довільний HTML
```

### Конвеєр рендерингу

```
{% crispy form %}
     │
     ▼
crispy_forms templatetag
     │  Знаходить form.helper
     │  Знаходить form.helper.layout
     ▼
Layout.render(form, context)
     │
     ├── Fieldset.render()
     │   ├── Field('title').render()  → field.html template
     │   └── Row.render()
     │       └── Column.render()
     ├── Submit.render()              → baseinput.html template
     └── HTML.render()               → direct string
     │
     ▼
Bootstrap 5 HTML
(form-control, mb-3, row, col-md-4, invalid-feedback...)
```

### Атрибути Layout об'єктів

```python
# kwargs → HTML атрибути
Field('title', placeholder='Підказка')   # placeholder="Підказка"
Field('title', autofocus=True)           # autofocus
Field('title', data_custom="val")        # data-custom="val" (підкреслення → дефіс)
Field('title', css_class="extra")        # додатковий CSS клас
Field('title', type="hidden")            # прихований input

# Обгортаючий div
Field('title', wrapper_class="mt-3")     # клас для <div class="mb-3 mt-3">
```

### Де crispy vs де ручний HTML — правило

| Ситуація | Підхід |
|----------|--------|
| Форма займає цілу сторінку | `{% crispy form %}` — повний контроль через Layout |
| Швидкий прототип | `{{ form\|crispy }}` — без FormHelper, просто Bootstrap-стилі |
| Одне поле вбудоване в сторінку | `{{ form.title\|as_crispy_field }}` |
| Форма без Bootstrap (API, email) | `{{ form.as_p }}` або `form.cleaned_data` напряму |

---

## 05 · DASHBOARD ARCHITECTURE

> **SaaS Dashboard** — UI-паттерн для застосунків:
> фіксований sidebar зліва, topbar зверху, scrollable контент по центру.
> Gmail, Notion, Linear — всі побудовані на цьому паттерні.

### Структура Dashboard

```
┌──────────┬───────────────────────────────────────────────────┐
│          │  Topbar: заголовок / пошук / юзер-dropdown        │
│ Sidebar  ├───────────────────────────────────────────────────┤
│          │                                                   │
│ Бренд    │  ← {% block content %}                            │
│ ─────    │                                                   │
│ НОТАТКИ  │  Нотатки / Форма / Записники / Задачі...         │
│  Записн. │                                                   │
│  Всі     │                                                   │
│  + Нова  │                                                   │
│ ЗАДАЧІ   │                                                   │
│  Справи  │                                                   │
│  Покупки │                                                   │
│ ─────    │                                                   │
│ [Запис.] │  (якщо є)                                         │
│ ТЕГИ     │                                                   │
│  + Новий │                                                   │
└──────────┴───────────────────────────────────────────────────┘
```

### Sidebar Context Processor

Sidebar показує **записники** і **теги** — вони потрібні на КОЖНІЙ сторінці.
Але передавати їх з кожного view вручну — це дублювання:

```python
# ❌ Погано — дублювання у кожному view
def note_list(request):
    notes = selectors.get_user_notes(request.user)
    notebooks = selectors.get_user_notebooks(request.user)  # дублювання
    tags = selectors.get_user_tags(request.user)            # дублювання
    return render(request, '...', {'notes': notes, 'notebooks': notebooks, 'tags': tags})

def note_create(request):
    notebooks = selectors.get_user_notebooks(request.user)  # дублювання знову
    tags = selectors.get_user_tags(request.user)            # дублювання знову
    ...
```

**Рішення** — `context_processors.py`:

```python
# ✅ Добре — один раз, автоматично для всіх views
def sidebar_context(request):
    if not request.user.is_authenticated:
        return {}
    return {
        'sidebar_notebooks': selectors.get_user_notebooks(request.user),
        'sidebar_tags': selectors.get_user_tags(request.user),
    }
```

```python
# settings.py — реєструємо процесор
TEMPLATES = [{
    'OPTIONS': {
        'context_processors': [
            ...
            'hello_app.context_processors.sidebar_context',  # ← тут
        ]
    }
}]
```

Тепер `{{ sidebar_notebooks }}` і `{{ sidebar_tags }}` доступні **в кожному шаблоні** автоматично.

### Active State у навігації

```html
<!-- Підсвічуємо активний пункт меню через request.resolver_match -->
<a href="{% url 'hello_app:note_list' %}"
   class="nav-link text-white {% if request.resolver_match.url_name == 'note_list' %}active{% endif %}">
  Всі нотатки
</a>
```

`request.resolver_match.url_name` повертає ім'я поточного URL — без додаткових змінних у View.

---

## Крок 0 — Запуск

**1. Перейди в папку проєкту (з кореня репозиторію курсу):**

```
cd module_4\lessons\lesson_35_django_forms\crispy_notes_project
```

**2. Створи virtual environment:**

```
python -m venv venv
```

**3. Активуй його — Windows (PowerShell):**

```
venv\Scripts\Activate.ps1
```

**4. …або Linux / Mac:**

```
source venv/bin/activate
```

**5. Онови pip:**

```
python -m pip install --upgrade pip
```

**6. Встанови залежності:**

```
pip install -r requirements.txt
```

**7. Створи таблиці в базі даних:**

```
python manage.py migrate
```

**8. Створи адміністратора:**

```
python manage.py createsuperuser
```

**9. Запусти сервер і відкрий http://127.0.0.1:8000/notes/ :**

```
python manage.py runserver
```

**10. Запусти тести (у другому терміналі або після `Ctrl + C`):**

```
python manage.py test
```

### Що дивитись у браузері

| URL | Що показує | Що спробувати |
|-----|-----------|---------------|
| `http://127.0.0.1:8000/register/` | Реєстрація нового користувача | Створи двох користувачів — далі перевіриш, що кожен бачить лише своє |
| `http://127.0.0.1:8000/accounts/login/` | Вхід | Відкрий `/notes/` без входу — потрапиш сюди з `?next=/notes/` |
| `http://127.0.0.1:8000/notes/` | Dashboard: список нотаток + sidebar | Познач у формі «Закріплена» — нотатка стане першою; пошук у topbar (`?q=`), клік на записник чи тег у sidebar — фільтр |
| `http://127.0.0.1:8000/notes/new/` | **Tier 3**: `{% crispy form %}` — Bootstrap форма з Layout | Надішли порожню форму — помилки під полями; у списку записників — лише твої |
| `http://127.0.0.1:8000/notebooks/` | Список записників | Створи записник і вибери його у формі нотатки |
| `http://127.0.0.1:8000/todo/` | Списки справ (ЗАДАЧІ секція) | Поділись списком з другим користувачем (кнопка «Поділитись») і увійди ним |
| `http://127.0.0.1:8000/shopping/` | Списки покупок | Додай товари, відміть куплені |
| `http://127.0.0.1:8000/admin/` | Django Admin | Подивись, що в кожної нотатки є власник (`user`) |

> **Tier 1 і Tier 2 як код для порівняння** (не як живі URL):
> - Tier 1 (`form.as_p`): [Крок 5](#крок-5--tier-1-raw) цього README
> - Tier 2 (manual Bootstrap): [`django_bootstrap_project/`](../django_bootstrap_project/)

---

## Крок 1 — Settings

```python
# hello_project/settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    ...
    'crispy_forms',        # ← 1. базовий пакет
    'crispy_bootstrap5',   # ← 2. template pack для Bootstrap 5
    'debug_toolbar',
    'hello_app',
]

# Налаштовуємо crispy
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"
```

```python
# Де шукати шаблони — критично для 3-рівневої ієрархії
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],   # ← глобальні шаблони (base.html, layouts/)
    'APP_DIRS': True,                   # ← шаблони у hello_app/templates/hello_app/
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.request',  # ← для request.user, request.resolver_match
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
            'hello_app.context_processors.sidebar_context', # ← sidebar notebooks/tags
        ],
    },
}]

# Django Messages → Bootstrap alert класи
from django.contrib.messages import constants as messages_constants
MESSAGE_TAGS = {
    messages_constants.DEBUG: 'secondary',
    messages_constants.INFO: 'info',
    messages_constants.SUCCESS: 'success',
    messages_constants.WARNING: 'warning',
    messages_constants.ERROR: 'danger',  # ← Bootstrap: alert-danger (не alert-error!)
}

LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/notes/'
```

> **Чому `'DIRS': [BASE_DIR / 'templates']`?**
> `base.html` і `layouts/dashboard.html` — глобальні шаблони, не прив'язані до app.
> Django шукає шаблони у двох місцях: `DIRS` (глобальні) і `APP_DIRS` (у кожному app).

---

## Крок 2 — base.html

**Місце:** `crispy_notes_project/templates/base.html`

`base.html` — HTML-скелет. Тут ТІЛЬКИ:
- DOCTYPE, `<head>`, `<body>`
- Bootstrap 5 CDN
- Bootstrap Icons CDN
- Глобальний CSS
- Один `{% block body %}` — весь застосунок йде сюди

```html
<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CrispyNotes</title>

  <!-- Bootstrap 5 CSS -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <!-- Bootstrap Icons -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css" rel="stylesheet">
</head>
<body>

  {% block body %}{% endblock %}    ← весь застосунок тут

  <!-- Bootstrap JS -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

> **Правило:** base.html не знає нічого про sidebar, навігацію або контент.
> Він відповідає тільки за: "я правильний HTML5 документ з Bootstrap".

---

## Крок 3 — layouts/dashboard.html

**Місце:** `crispy_notes_project/templates/layouts/dashboard.html`

Рівень 2 ієрархії. Він:
- Extends `base.html`
- Заповнює `{% block body %}` повною Dashboard-розміткою
- Надає два слоти для дочірніх шаблонів:
  - `{% block topbar_title %}` — заголовок у topbar
  - `{% block content %}` — основний контент сторінки

```html
{% extends 'base.html' %}
{% load static %}

{% block body %}
<div class="d-flex vh-100 overflow-hidden">

  <!-- ════════════════════ SIDEBAR ════════════════════ -->
  <nav id="sidebar" class="sidebar d-flex flex-column p-3 text-bg-dark" style="width: 260px;">

    <!-- Бренд -->
    <a href="{% url 'hello_app:note_list' %}" class="d-flex align-items-center text-white mb-3">
      <i class="bi bi-journal-text fs-4 me-2"></i>
      <span class="fs-5 fw-semibold">CrispyNotes</span>
    </a>
    <hr>

    <!-- НОТАТКИ section -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Нотатки</p>
    <ul class="nav nav-pills flex-column mb-3">
      <li>
        <a href="{% url 'hello_app:notebook_list' %}"
           class="nav-link {% if 'notebook' in request.resolver_match.url_name %}active{% endif %}">
          <i class="bi bi-collection me-2"></i>Записники
        </a>
      </li>
      <li>
        <a href="{% url 'hello_app:note_list' %}"
           class="nav-link {% if request.resolver_match.url_name == 'note_list' %}active{% endif %}">
          <i class="bi bi-journal-text me-2"></i>Всі нотатки
        </a>
      </li>
      <li>
        <a href="{% url 'hello_app:note_create' %}"
           class="nav-link {% if request.resolver_match.url_name == 'note_create' %}active{% endif %}">
          <i class="bi bi-plus-circle me-2"></i>Нова нотатка
        </a>
      </li>
    </ul>

    <!-- ЗАДАЧІ section -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Задачі</p>
    <ul class="nav nav-pills flex-column mb-3">
      <li>
        <a href="{% url 'hello_app:todo_list' %}"
           class="nav-link d-flex justify-content-between {% if 'todo' in request.resolver_match.url_name %}active{% endif %}">
          <span><i class="bi bi-check2-square me-2"></i>Список справ</span>
          {% if sidebar_todo_count %}
          <span class="badge bg-primary rounded-pill">{{ sidebar_todo_count }}</span>
          {% endif %}
        </a>
      </li>
      <li>
        <a href="{% url 'hello_app:shopping_list' %}"
           class="nav-link d-flex justify-content-between {% if 'shopping' in request.resolver_match.url_name %}active{% endif %}">
          <span><i class="bi bi-cart me-2"></i>Покупки</span>
          {% if sidebar_shopping_count %}
          <span class="badge bg-secondary rounded-pill">{{ sidebar_shopping_count }}</span>
          {% endif %}
        </a>
      </li>
    </ul>
    <hr>

    <!-- Записники (список, з sidebar_context — context processor!) -->
    {% if sidebar_notebooks %}
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Записники</p>
    <ul class="nav nav-pills flex-column mb-3">
      {% for nb in sidebar_notebooks %}
      <li>
        <a href="{% url 'hello_app:note_list' %}?notebook={{ nb.pk }}"
           class="nav-link py-1 d-flex justify-content-between">
          <span><span style="color: {{ nb.color }};">●</span> {{ nb.title|truncatechars:18 }}</span>
          <span class="badge bg-secondary">{{ nb.note_count }}</span>
        </a>
      </li>
      {% endfor %}
    </ul>
    {% endif %}

    <!-- ТЕГИ section (завжди видимий header) -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Теги</p>
    {% if sidebar_tags %}
    <div class="px-2 mb-2 d-flex flex-wrap gap-1">
      {% for tag in sidebar_tags %}
      <a href="{% url 'hello_app:note_list' %}?tag={{ tag.pk }}"
         class="badge text-decoration-none"
         style="background-color: {{ tag.color }}; color: white;">
        #{{ tag.name }}
      </a>
      {% endfor %}
    </div>
    {% endif %}
    <ul class="nav nav-pills flex-column mb-3">
      <li>
        <a href="{% url 'hello_app:tag_create' %}" class="nav-link">
          <i class="bi bi-tags me-2"></i>Новий тег
        </a>
      </li>
    </ul>
  </nav>
  <!-- /SIDEBAR -->

  <!-- ════════════════════ MAIN ════════════════════ -->
  <div class="d-flex flex-column flex-grow-1 overflow-auto">

    <!-- TOPBAR: заголовок | пошук | юзер-dropdown -->
    <header class="topbar d-flex align-items-center px-4 py-2">
      <h6 class="mb-0 me-auto fw-semibold">
        {% block topbar_title %}Нотатки{% endblock %}   ← дочірні шаблони підставляють заголовок
      </h6>
      <form class="d-flex me-3" method="get" action="{% url 'hello_app:note_list' %}">
        <input type="search" name="q" class="form-control form-control-sm" placeholder="Пошук нотаток...">
        <button class="btn btn-sm btn-outline-secondary ms-1" type="submit">
          <i class="bi bi-search"></i>
        </button>
      </form>
      <!-- Профіль / Вихід (dropdown праворуч) -->
      <div class="dropdown">
        <a href="#" class="d-flex align-items-center text-decoration-none dropdown-toggle"
           data-bs-toggle="dropdown">
          <i class="bi bi-person-circle fs-5 me-1"></i>
          <span class="small fw-semibold">{{ request.user.username }}</span>
        </a>
        <ul class="dropdown-menu dropdown-menu-dark dropdown-menu-end shadow">
          <li><a class="dropdown-item" href="{% url 'hello_app:notebook_list' %}">Мої записники</a></li>
          <li><hr class="dropdown-divider"></li>
          <li>
            <form method="post" action="{% url 'logout' %}">
              {% csrf_token %}
              <button type="submit" class="dropdown-item text-danger">Вийти</button>
            </form>
          </li>
        </ul>
      </div>
    </header>

    <!-- Django Messages → Bootstrap Alerts -->
    {% if messages %}
    <div class="px-4 pt-3">
      {% for message in messages %}
      <div class="alert alert-{{ message.tags }} alert-dismissible fade show">
        {{ message }}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
      </div>
      {% endfor %}
    </div>
    {% endif %}

    <!-- PAGE CONTENT -->
    <main class="flex-grow-1 p-4">
      {% block content %}{% endblock %}   ← дочірні шаблони підставляють контент
    </main>

  </div>
  <!-- /MAIN -->

</div>
{% endblock %}
```

---

## Крок 4 — Сторінки

**Місце:** `hello_app/templates/hello_app/`

Дочірні шаблони (рівень 3) пишуть **тільки контент**. Sidebar, topbar, Bootstrap — безкоштовно.

**Приклад `note_list.html`:**

```html
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Мої нотатки{% endblock %}    ← тільки заголовок

{% block content %}
{# Тільки контент сторінки — sidebar/topbar вже є #}

{% if notes %}
<div class="row row-cols-1 row-cols-md-2 g-3">
  {% for note in notes %}
  <div class="col">
    <div class="card h-100">
      ...
    </div>
  </div>
  {% endfor %}
</div>
{% else %}
  {% include 'components/empty_state.html' with icon="bi-journal" message="Ще немає нотаток" %}
{% endif %}

{% endblock %}
```

---

## Крок 5 — Tier 1: Raw

**Мета:** показати що є у Django "з коробки", без жодних стилів.

> Окремого проєкту з Tier 1 у курсі немає — це те, що Django дає «з коробки».
> Код нижче — для порівняння концепцій.

```python
# views.py
@login_required
def note_create_raw(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, user=request.user)
        if form.is_valid():
            # той самий service що і в Tier 3
            note = services.create_note(
                user=request.user,
                **form.cleaned_data_for_service(),
            )
            return redirect('hello_app:note_detail', pk=note.pk)
    else:
        form = NoteForm(user=request.user)

    return render(request, 'hello_app/note_form_raw.html', {
        'form': form,
        'title': 'Нова нотатка (Raw)',
        'current_tier': 'raw',
    })
```

```html
<!-- note_form_raw.html -->
{% extends 'layouts/dashboard.html' %}
{% block content %}

<form method="post">
  {% csrf_token %}
  {{ form.as_p }}    ← Django генерує <p><label><input></p> для кожного поля
  <button type="submit" class="btn btn-warning">Зберегти</button>
</form>

{% endblock %}
```

**Що `as_p` генерує для `title`:**
```html
<p>
  <label for="id_title">Заголовок:</label>
  <input type="text" name="title" maxlength="200" required id="id_title">
</p>
```

Немає `class="form-control"`. Немає Bootstrap. Виглядає погано, але **функціонує коректно**.

---

## Крок 6 — Tier 2: Manual

**Мета:** показати повний Bootstrap HTML — щоб зрозуміти від чого рятує Tier 3.

> Tier 2 реалізовано у [`django_bootstrap_project`](../django_bootstrap_project/) — там форми з ручним Bootstrap HTML.
> Код нижче — для порівняння концепцій.

```html
<!-- note_form_manual.html — дивись скільки коду для ОДНОГО поля -->
<form method="post">
  {% csrf_token %}

  <!-- Поле: title  ← 14 рядків HTML тільки для одного поля -->
  <div class="mb-3">
    <label for="{{ form.title.id_for_label }}" class="form-label fw-semibold">
      {{ form.title.label }}
      {% if form.title.field.required %}<span class="text-danger">*</span>{% endif %}
    </label>
    <input type="text"
           name="{{ form.title.html_name }}"
           id="{{ form.title.id_for_label }}"
           value="{{ form.title.value|default:'' }}"
           placeholder="Назва нотатки..."
           class="form-control {% if form.title.errors %}is-invalid{% endif %}"
           autofocus>
    {% if form.title.errors %}
      {% for error in form.title.errors %}
      <div class="invalid-feedback">{{ error }}</div>
      {% endfor %}
    {% endif %}
  </div>

  <!-- ... ще ~65 рядків для priority, notebook, content, tags, is_pinned ... -->

  <button type="submit" class="btn btn-secondary">Зберегти</button>
</form>
```

**Підрахунок рядків:**
```
title:     14 рядків
priority:  12 рядків (select)
notebook:  14 рядків (select + queryset)
content:   12 рядків (textarea)
tags:      14 рядків (multiple select)
is_pinned: 10 рядків (checkbox)
buttons:    3 рядки
─────────────────
ВСЬОГО:   ~80 рядків HTML тільки для форми
```

> Помнож на 5 форм у застосунку → **400 рядків дублювання**.
> Змінив Bootstrap-версію → правиш 400 рядків.

---

## Крок 7 — Tier 3: Crispy

**Мета:** замінити 80 рядків HTML на 10 рядків Python.

### forms.py — повний код `NoteForm`

```python
# hello_app/forms.py
from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import (
    Layout, Submit, Row, Column,
    Fieldset, HTML, Div, Field
)
from .models import Note, Notebook, Tag


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content', 'priority', 'notebook', 'tags', 'is_pinned']
        # ↑ НІ ЖОДНИХ widget attrs — crispy додає Bootstrap-класи автоматично!

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        # Security: фільтруємо FK по поточному user
        if user is not None:
            self.fields['notebook'].queryset = Notebook.objects.filter(user=user)
            self.fields['tags'].queryset = Tag.objects.filter(user=user)

        # FormHelper — описуємо форму Python-кодом
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_id = 'note-form'

        # Layout — структура полів
        self.helper.layout = Layout(
            # Секція 1: основна інформація
            Fieldset('Основна інформація',
                Field('title', placeholder='Назва нотатки...', autofocus=True),
                Row(
                    Column('priority', css_class='col-md-4'),
                    Column('notebook', css_class='col-md-8'),
                ),
            ),
            # Секція 2: зміст
            Fieldset('Зміст нотатки',
                Field('content', rows=8, placeholder='Текст нотатки...'),
            ),
            # Секція 3: теги та опції
            Fieldset('Теги та параметри',
                'tags',
                Div(Field('is_pinned'), css_class='form-check mt-2'),
            ),
            # Розділювач
            HTML('<hr class="my-4">'),
            # Кнопки
            Submit('submit', 'Зберегти нотатку', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )
```

### note_form.html — весь шаблон

```html
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-8">
    <div class="card shadow-sm">
      <div class="card-header bg-primary text-white">
        <h6 class="mb-0"><i class="bi bi-journal-plus me-2"></i>{{ title }}</h6>
      </div>
      <div class="card-body">

        {% crispy form %}

        {# ↑ Один тег замість 80 рядків HTML.
           FormHelper + Layout у forms.py описують ВСЮ Bootstrap-розмітку. #}

      </div>
    </div>
  </div>
</div>
{% endblock %}
```

### Що робить `{% crispy form %}` покроково

```
1. {% load crispy_forms_tags %} — реєструє тег

2. {% crispy form %} — викликає do_uni_form() в crispy_forms_tags.py

3. Знаходить form.helper — наш FormHelper з Layout

4. Рендерить form.helper.layout:
   ├── Fieldset('Основна інформація', ...) →
   │     <fieldset>
   │       <legend>Основна інформація</legend>
   │       ...поля...
   │     </fieldset>
   │
   ├── Field('title', placeholder='...') →
   │     <div class="mb-3">
   │       <label for="id_title" class="form-label">Заголовок *</label>
   │       <input type="text" name="title" id="id_title"
   │              class="form-control" placeholder="Назва нотатки..."
   │              autofocus>
   │     </div>
   │
   ├── Row(Column('priority', css_class='col-md-4'), ...) →
   │     <div class="row">
   │       <div class="col-md-4">...priority field...</div>
   │       <div class="col-md-8">...notebook field...</div>
   │     </div>
   │
   └── Submit('submit', 'Зберегти') →
         <input type="submit" value="Зберегти" class="btn btn-primary me-2">

5. Додає <form method="post"> та {% csrf_token %} автоматично
```

### Порівняння views для Tier 3

```python
# views.py — view для Tier 3 нічим особливим не відрізняється від Tier 2!
# Crispy — це виключно рівень PRESENTATION, не бізнес-логіки.

@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, user=request.user)
        if form.is_valid():
            note = services.create_note(
                user=request.user,
                title=form.cleaned_data['title'],
                content=form.cleaned_data['content'],
                priority=form.cleaned_data['priority'],
                notebook=form.cleaned_data.get('notebook'),
                tag_ids=[t.pk for t in form.cleaned_data.get('tags', [])],
                is_pinned=form.cleaned_data.get('is_pinned', False),
            )
            messages.success(request, f'Нотатку "{note.title}" створено!')
            return redirect('hello_app:note_detail', pk=note.pk)
    else:
        form = NoteForm(user=request.user)

    return render(request, 'hello_app/note_form.html', {
        'form': form,
        'title': 'Нова нотатка',
        'current_tier': 'crispy',
    })
```

> **Висновок:** view викликає ту саму `services.create_note()` для всіх трьох рівнів.
> Crispy не змінює бізнес-логіку. Він змінює тільки те як форма **виглядає**.

### Патерн: `form_tag = False` — вбудовані форми

Іноді форма є **частиною більшої сторінки**, а не окремою сторінкою.
Наприклад: список завдань + inline-форма для додавання нового завдання на тій самій сторінці.

**Проблема:** якщо у шаблоні вже є `<form action="/todo/5/items/add/">`, а crispy теж рендерить
`<form>` — виходить nested `<form>` — **невалідний HTML**, браузери ігнорують внутрішній `<form>`.

**Рішення:** `self.helper.form_tag = False` — crispy рендерить тільки поля та кнопки,
але **не** `<form>...</form>` обгортку. Шаблон сам надає тег форми.

```python
# forms.py — TodoItemForm: вбудовується всередині <form> що є в шаблоні
class TodoItemForm(forms.Form):
    text = forms.CharField(max_length=500, label='Завдання')
    due_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False          # ← не рендерити <form>...</form>
        self.helper.form_show_labels = False  # ← без label (компактний вигляд)
        self.helper.layout = Layout(
            Row(
                Column(Field('text', placeholder='Нове завдання...'), css_class='col-md-7'),
                Column(Field('due_date'), css_class='col-md-3'),
                Column(Submit('submit', '+ Додати', css_class='btn btn-primary w-100'),
                       css_class='col-md-2'),
            ),
        )
```

```html
<!-- todo_detail.html — шаблон надає <form> тег, crispy — тільки поля -->
<form method="post" action="{% url 'hello_app:todo_item_add' list.pk %}">
  {% csrf_token %}
  {% crispy item_form %}   ← рендерить Row з полями та кнопкою, але БЕЗ <form>
</form>
```

| Сценарій | `form_tag` |
|----------|-----------|
| Форма займає окрему сторінку (note_create, note_edit) | `True` (за замовчуванням) |
| Форма вбудована у сторінку (inline add item) | `False` |

---

## Крок 8 — Context Processor

```python
# hello_app/context_processors.py
from django.db import OperationalError
from django.db.models import Q
from .models import TodoList, ShoppingList
from . import selectors


def sidebar_context(request):
    """
    Автоматично додає sidebar_notebooks, sidebar_tags і лічильники задач у кожен шаблон.
    Виконується при кожному запиті для автентифікованих користувачів.
    """
    if not request.user.is_authenticated:
        return {
            'sidebar_notebooks': [], 'sidebar_tags': [],
            'sidebar_todo_count': 0, 'sidebar_shopping_count': 0,
        }

    user = request.user

    # try/except — захист якщо міграція ще не застосована (нові M2M таблиці)
    try:
        todo_count = TodoList.objects.filter(
            Q(user=user) | Q(shared_with=user), is_completed=False
        ).distinct().count()
        shopping_count = ShoppingList.objects.filter(
            Q(user=user) | Q(shared_with=user)
        ).distinct().count()
    except OperationalError:
        todo_count = 0
        shopping_count = 0

    return {
        'sidebar_notebooks': selectors.get_user_notebooks(user),
        'sidebar_tags': selectors.get_user_tags(user),
        'sidebar_todo_count': todo_count,       # ← badge у "Список справ"
        'sidebar_shopping_count': shopping_count,  # ← badge у "Покупки"
    }
```

> **Навіщо `try/except OperationalError`?**
> Context processor виконується при **кожному** запиті. Якщо міграція для нової таблиці
> ще не застосована (наприклад, під час розробки після `git pull`), QuerySet впаде з
> `OperationalError: no such table`. Guard дозволяє серверу продовжити роботу — лічильники
> просто повернуть 0 замість 500 помилки.

**Реєстрація у settings.py:**
```python
'context_processors': [
    'django.template.context_processors.request',
    'django.contrib.auth.context_processors.auth',
    'django.contrib.messages.context_processors.messages',
    'hello_app.context_processors.sidebar_context',   # ← наш
],
```

**Використання у будь-якому шаблоні (без передачі з View):**
```html
{% for nb in sidebar_notebooks %}
  <a href="?notebook={{ nb.pk }}">{{ nb.title }}</a>
{% endfor %}
```

> **Важливо:** Context processor виконується при **кожному** HTTP запиті.
> Тому selector повинен бути ефективним — `select_related`, `annotate`, не N+1.

---

## Крок 9 — Components

**Місце:** `crispy_notes_project/templates/components/`

Компоненти — повторювані блоки UI, що використовуються через `{% include %}`.

### `components/empty_state.html`

```html
{# Порожній стан — "у вас ще немає нотаток" #}
<div class="text-center py-5">
  <i class="bi {{ icon|default:'bi-inbox' }} display-1 text-muted"></i>
  <p class="text-muted mt-3">{{ message }}</p>
  {% if action_url %}
  <a href="{{ action_url }}" class="btn btn-primary">{{ action_label }}</a>
  {% endif %}
</div>
```

**Використання:**
```html
{% if not notes %}
  {% include 'components/empty_state.html' with
     icon="bi-journal"
     message="Ще немає нотаток"
     action_url=note_create_url
     action_label="Створити першу" %}
{% endif %}
```

### `components/pagination.html`

```html
{# Bootstrap Pagination #}
{% if page_obj.has_other_pages %}
<nav>
  <ul class="pagination justify-content-center">
    {% if page_obj.has_previous %}
    <li class="page-item">
      <a class="page-link" href="?page={{ page_obj.previous_page_number }}">←</a>
    </li>
    {% endif %}

    {% for num in page_obj.paginator.page_range %}
    <li class="page-item {% if page_obj.number == num %}active{% endif %}">
      <a class="page-link" href="?page={{ num }}">{{ num }}</a>
    </li>
    {% endfor %}

    {% if page_obj.has_next %}
    <li class="page-item">
      <a class="page-link" href="?page={{ page_obj.next_page_number }}">→</a>
    </li>
    {% endif %}
  </ul>
</nav>
{% endif %}
```

### `components/confirm_modal.html`

```html
{# Bootstrap Modal для підтвердження видалення #}
<div class="modal fade" id="confirmModal" tabindex="-1">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header bg-danger text-white">
        <h5 class="modal-title">Підтвердити видалення</h5>
        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        Ви впевнені що хочете видалити <strong id="deleteItemName"></strong>?
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Скасувати</button>
        <form id="deleteForm" method="post">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">Видалити</button>
        </form>
      </div>
    </div>
  </div>
</div>
```

---

<!-- FULL-BUILD:START -->
---

## Частина 2 — Повна збірка проєкту з нуля (увесь код)

> Розділи вище пояснюють **ідеї**: три рівні шаблонів, crispy, context processor.
> Тут — **увесь** проєкт файл за файлом, у тому порядку, в якому його збирають.
> Кожен файл наведено повністю, саме так, як він лежить у папці `crispy_notes_project/`.
> Якщо хочеш просто запустити готовий проєкт — дивись [Крок 0](#крок-0--запуск).

**Що отримаєш у кінці:**

| Адреса | Що там |
|---|---|
| `/` | головна-вітрина (для гостя), авторизованого перекидає на `/notes/` |
| `/accounts/login/`, `/register/` | вхід і реєстрація |
| `/notes/` … `/notes/<id>/delete/` | нотатки: список з пошуком і фільтрами, створення, перегляд, редагування, видалення |
| `/notebooks/`, `/tags/new/` | записники й теги |
| `/todo/…`, `/shopping/…` | списки справ і покупок, зі спільним доступом |
| `/notes/<id>/reminders/add/` | нагадування до нотатки |
| `/admin/` | адмінка |

> **Ядро уроку 35** — кроки С3 (settings), С8 (forms з FormHelper), С9 (context processor) і С12–С13 (три рівні шаблонів).
> Моделі, services/selectors, вхід і спільний доступ тут дано готовими, щоб dashboard мав що показувати; детально їх розбирають уроки 41 (вхід, права) і 45 (services/selectors).

### С1 — Нова папка, venv, пакети

Створи папку проєкту і перейди в неї:

```
mkdir crispy_notes_project
```

```
cd crispy_notes_project
```

Створи і активуй virtual environment (Windows PowerShell; Linux/Mac — `source venv/bin/activate`):

```
python -m venv venv
```

```
venv\Scripts\Activate.ps1
```

Створи файл `requirements.txt`:

```text title="requirements.txt"
Django>=5.2,<6.0
django-crispy-forms>=2.3
crispy-bootstrap5>=2024.2
django-debug-toolbar>=4.0
```

| Пакет | Навіщо |
|---|---|
| `Django` | фреймворк |
| `django-crispy-forms` | `FormHelper`, `Layout`, тег `{% crispy %}` |
| `crispy-bootstrap5` | «template pack»: як саме crispy малює поля в Bootstrap 5 |
| `django-debug-toolbar` | SQL-панель для розробки |

Встанови пакети:

```
pip install -r requirements.txt
```

### С2 — Проєкт і застосунок

```
django-admin startproject hello_project .
```

```
python manage.py startapp hello_app
```

Створи папки для спільних шаблонів і статики (поза застосунком). PowerShell:

```
mkdir templates\layouts, templates\components, templates\registration, static\css
```

Linux / Mac:

```
mkdir -p templates/layouts templates/components templates/registration static/css
```

І папки застосунку для його шаблонів і CSS. PowerShell:

```
mkdir hello_app\templates\hello_app, hello_app\static\hello_app\css
```

Linux / Mac:

```
mkdir -p hello_app/templates/hello_app hello_app/static/hello_app/css
```

### С3 — `hello_project/settings.py`

Заміни весь файл. Що тут нового порівняно з `django_bootstrap_project`:

- `crispy_forms` і `crispy_bootstrap5` в `INSTALLED_APPS` + `CRISPY_TEMPLATE_PACK = "bootstrap5"`;
- `TEMPLATES["DIRS"] = [BASE_DIR / "templates"]` — Django шукатиме шаблони ще й у кореневій `templates/` (там `base.html`, `layouts/`, `components/`, `registration/`);
- наш context processor `hello_app.context_processors.sidebar_context` — дані sidebar для кожної сторінки;
- `MESSAGE_TAGS` — рівні Django messages → кольори Bootstrap-алертів (`error` → `danger`);
- `STATICFILES_DIRS` — коренева папка `static/`;
- `LOGIN_URL`, `LOGIN_REDIRECT_URL`, `LOGOUT_REDIRECT_URL` — куди вести на вхід і після нього.

```python title="hello_project/settings.py"
"""
Django settings for crispy_notes_project.

Що нового порівняно з django_bootstrap_project:
  + crispy_forms      → FormHelper + Layout замість raw widget attrs
  + crispy_bootstrap5 → Bootstrap5 template pack для crispy
  - unfold            → прибрано (акцент цього проєкту — фронтенд, не адмін)
  - django_bootstrap5 → прибрано (crispy заміняє його для форм)

TEMPLATES → DIRS: [BASE_DIR / "templates"]
  → дозволяє шаблонам в templates/ (layouts/, components/) знаходитись поза apps
  → APP_DIRS: True → hello_app/templates/ теж шукається автоматично
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-crispy-notes-dev-key-change-in-production"

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # ── Crispy Forms ────────────────────────────────────────────────────────────
    "crispy_forms",       # core: FormHelper, Layout objects
    "crispy_bootstrap5",  # Bootstrap5 template pack
    # ── Debug ────────────────────────────────────────────────────────────────────
    "debug_toolbar",
    # ── Our app ──────────────────────────────────────────────────────────────────
    "hello_app",
]

# ── Crispy Forms Config ──────────────────────────────────────────────────────────
# Tells crispy-forms which HTML/CSS to generate
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

MIDDLEWARE = [
    "debug_toolbar.middleware.DebugToolbarMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

INTERNAL_IPS = ["127.0.0.1"]

ROOT_URLCONF = "hello_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # ── DIRS: project-level templates (base.html, layouts/, components/) ──
        # Without this, {% extends 'layouts/dashboard.html' %} would fail!
        # APP_DIRS only searches <app>/templates/, not project root templates/
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,   # also searches hello_app/templates/hello_app/
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # Sidebar: notebooks + tags available in every template
                "hello_app.context_processors.sidebar_context",
            ],
        },
    },
]

WSGI_APPLICATION = "hello_project.wsgi.application"

# ── Messages → Bootstrap alert variants ─────────────────────────────────────────
from django.contrib.messages import constants as messages_constants
MESSAGE_TAGS = {
    messages_constants.DEBUG:   'secondary',
    messages_constants.INFO:    'info',
    messages_constants.SUCCESS: 'success',
    messages_constants.WARNING: 'warning',
    messages_constants.ERROR:   'danger',
}

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "uk"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# ── Static files ─────────────────────────────────────────────────────────────────
STATIC_URL = "/static/"
# STATICFILES_DIRS: project-level static/ (custom CSS overrides)
# hello_app/static/ is found automatically via APP_DIRS
STATICFILES_DIRS = [BASE_DIR / "static"]

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Auth redirects
LOGIN_URL = "/accounts/login/"
LOGIN_REDIRECT_URL = "/notes/"
LOGOUT_REDIRECT_URL = "/accounts/login/"
```

> `SECRET_KEY` тут навчальний. Для справжнього сайту ключ беруть зі змінної середовища (урок 50).

### С4 — `hello_project/urls.py`

`accounts/` підключає вбудовані view Django для входу й виходу (`/accounts/login/`, `/accounts/logout/`). Шаблон входу вони шукають у `registration/login.html` — його створимо в кроці С12.

```python title="hello_project/urls.py"
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from debug_toolbar.toolbar import debug_toolbar_urls

urlpatterns = [
    path("admin/", admin.site.urls),
    # Django built-in auth: login, logout, password change
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("hello_app.urls", namespace="hello_app")),
] + debug_toolbar_urls()
```

### С5 — Моделі: `hello_app/models.py`

Вісім моделей. Кожен запис належить користувачу (`user = ForeignKey(User)`), тому кожен бачить лише своє.

| Модель | Що це | Зв'язки |
|---|---|---|
| `UserProfile` | профіль користувача | 1:1 з `User` |
| `Tag` | тег `#робота` | належить `User`; M:N з `Note` |
| `Notebook` | записник | належить `User`; 1:N з `Note` |
| `Note` | нотатка: `priority`, `is_pinned`, `is_archived` | записник (`SET_NULL`), теги (M:N) |
| `Reminder` | нагадування до нотатки | належить `Note` (`CASCADE`) |
| `TodoList` / `TodoItem` | список справ і його пункти | `shared_with` — з ким поділились |
| `ShoppingList` / `ShopItem` | список покупок і товари | `shared_with` — з ким поділились |

Нове порівняно з уроком 34: `ManyToManyField` (теги), `indexes` (прискорюють типові запити) і `CheckConstraint` (база сама не дасть записати пріоритет 7).

```python title="hello_app/models.py"
"""
models.py — Персональний менеджер записів

Модель Note з уроку 34, розширена записниками, тегами й власником.
У цьому проєкті акцент на Templates + Crispy Forms, а не на ORM.
Основи моделей і ORM — урок 34 (hello_project).

Архітектура (зв'язки між моделями):
    User ──1:1──► UserProfile
    User ──1:N──► Notebook, Note, Tag, TodoList, ShoppingList
    Notebook ──1:N──► Note        (SET_NULL)
    Note ──M:N──► Tag             (auto junction table)
    Note ──1:N──► Reminder        (CASCADE)
    TodoList ──1:N──► TodoItem    (CASCADE)
    ShoppingList ──1:N──► ShopItem (CASCADE)
"""

from django.conf import settings
from django.contrib.auth.models import User
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    display_name = models.CharField(max_length=100, blank=True)
    avatar_url = models.URLField(blank=True)
    timezone = models.CharField(max_length=50, default='UTC')
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Profile({self.user.username})"

    class Meta:
        verbose_name = 'Профіль користувача'
        verbose_name_plural = 'Профілі користувачів'


class Tag(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tags')
    name = models.CharField(max_length=50)
    color = models.CharField(max_length=7, default='#808080')

    def __str__(self):
        return f"#{self.name}"

    class Meta:
        unique_together = [('user', 'name')]
        ordering = ['name']
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'


class Notebook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notebooks')
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, default='#4A90E2')
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        marker = " [Default]" if self.is_default else ""
        return f"{self.title}{marker}"

    class Meta:
        ordering = ['-is_default', 'title']
        verbose_name = 'Записник'
        verbose_name_plural = 'Записники'


class Note(models.Model):
    PRIORITY_LOW = 1
    PRIORITY_MEDIUM = 2
    PRIORITY_HIGH = 3
    PRIORITY_URGENT = 4

    PRIORITY_CHOICES = [
        (PRIORITY_LOW, '🟢 Низький'),
        (PRIORITY_MEDIUM, '🟡 Середній'),
        (PRIORITY_HIGH, '🟠 Високий'),
        (PRIORITY_URGENT, '🔴 Терміново'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    notebook = models.ForeignKey(
        Notebook, on_delete=models.SET_NULL, null=True, blank=True, related_name='notes'
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name='notes')

    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    priority = models.PositiveSmallIntegerField(
        choices=PRIORITY_CHOICES,
        default=PRIORITY_LOW,
        validators=[MinValueValidator(1), MaxValueValidator(4)]
    )
    is_pinned = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        pin = "📌 " if self.is_pinned else ""
        return f"{pin}{self.title}"

    class Meta:
        ordering = ['-is_pinned', '-priority', '-updated_at']
        verbose_name = 'Нотатка'
        verbose_name_plural = 'Нотатки'
        indexes = [
            models.Index(fields=['user', '-updated_at'], name='cnote_user_updated_idx'),
            models.Index(fields=['user', 'is_pinned'], name='cnote_user_pinned_idx'),
        ]
        constraints = [
            models.CheckConstraint(
                check=models.Q(priority__gte=1) & models.Q(priority__lte=4),
                name='cnote_priority_valid_range'
            ),
        ]


class Reminder(models.Model):
    REPEAT_CHOICES = [
        ('none', 'Без повторення'),
        ('daily', 'Щодня'),
        ('weekly', 'Щотижня'),
        ('monthly', 'Щомісяця'),
    ]

    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name='reminders')
    remind_at = models.DateTimeField()
    message = models.CharField(max_length=500, blank=True)
    is_sent = models.BooleanField(default=False)
    repeat_pattern = models.CharField(max_length=20, choices=REPEAT_CHOICES, default='none')

    def __str__(self):
        return f"Нагадування для '{self.note.title}' о {self.remind_at:%d.%m %H:%M}"

    class Meta:
        ordering = ['remind_at']
        verbose_name = 'Нагадування'
        verbose_name_plural = 'Нагадування'


class TodoList(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todo_lists')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    shared_with = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='shared_todo_lists',
        blank=True,
        verbose_name='Поділитись з',
    )

    def __str__(self):
        return f"{'✅' if self.is_completed else '📋'} {self.title}"

    class Meta:
        ordering = ['is_completed', '-created_at']
        verbose_name = 'Список справ'
        verbose_name_plural = 'Списки справ'


class TodoItem(models.Model):
    todo_list = models.ForeignKey(TodoList, on_delete=models.CASCADE, related_name='items')
    text = models.CharField(max_length=500)
    is_done = models.BooleanField(default=False)
    order_position = models.PositiveIntegerField(default=0)
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{'☑' if self.is_done else '☐'} {self.text}"

    class Meta:
        ordering = ['order_position', 'id']


class ShoppingList(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shopping_lists')
    title = models.CharField(max_length=200)
    store_name = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    shared_with = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='shared_shopping_lists',
        blank=True,
        verbose_name='Поділитись з',
    )

    def __str__(self):
        return f"🛒 {self.title}"

    class Meta:
        ordering = ['-created_at']


class ShopItem(models.Model):
    UNIT_CHOICES = [('шт', 'Штуки'), ('кг', 'Кілограми'), ('л', 'Літри'), ('г', 'Грами')]

    shopping_list = models.ForeignKey(ShoppingList, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=8, decimal_places=2, default=1,
                                   validators=[MinValueValidator(0)])
    unit = models.CharField(max_length=5, choices=UNIT_CHOICES, default='шт')
    is_purchased = models.BooleanField(default=False)
    estimated_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{'✓' if self.is_purchased else '○'} {self.name} ({self.quantity} {self.unit})"

    class Meta:
        ordering = ['is_purchased', 'name']
        constraints = [
            models.CheckConstraint(check=models.Q(quantity__gt=0), name='cshop_item_positive_qty'),
        ]
```

Створи й застосуй міграції:

```
python manage.py makemigrations
```

```
python manage.py migrate
```

### С6 — Адмінка: `hello_app/admin.py`

Найпростіша реєстрація — щоб усі моделі було видно в `/admin/`.

```python title="hello_app/admin.py"
from django.contrib import admin
from .models import Note, Notebook, Tag, Reminder, TodoList, TodoItem, ShoppingList, ShopItem

admin.site.register(Note)
admin.site.register(Notebook)
admin.site.register(Tag)
admin.site.register(Reminder)
admin.site.register(TodoList)
admin.site.register(TodoItem)
admin.site.register(ShoppingList)
admin.site.register(ShopItem)
```

### С7 — Шари читання і запису: `selectors.py` і `services.py`

View не пише ORM-запити сама:

- **`selectors.py`** — тільки читання (`SELECT`): `select_related`/`prefetch_related` проти N+1, `annotate(Count(...))` для лічильників у sidebar.
- **`services.py`** — тільки зміни (`INSERT`/`UPDATE`/`DELETE`): `transaction.atomic()`, перевірка, що теги належать саме цьому користувачу.

Так ту саму логіку можна викликати з view, тесту чи (пізніше) API. Детально — урок 45.

```python title="hello_app/selectors.py"
"""
selectors.py — SELECT queries only (no mutations).

Детально про selectors і оптимізацію запитів — урок 45 і крок 3 Django-книги.
"""
from django.db.models import Count, Q, Prefetch
from django.utils import timezone

from .models import Note, Notebook, Tag, TodoList, TodoItem, ShoppingList, Reminder


def get_user_notes(user, *, archived=False, notebook=None, tag=None, search=None):
    qs = Note.objects.filter(
        user=user, is_archived=archived
    ).select_related('notebook').prefetch_related('tags')

    if notebook is not None:
        qs = qs.filter(notebook=notebook)
    if tag is not None:
        qs = qs.filter(tags=tag)
    if search:
        qs = qs.filter(Q(title__icontains=search) | Q(content__icontains=search))

    return qs.order_by('-is_pinned', '-priority', '-updated_at')


def get_note_detail(user, note_id):
    return Note.objects.select_related(
        'notebook', 'user'
    ).prefetch_related(
        'tags',
        Prefetch(
            'reminders',
            queryset=Reminder.objects.filter(
                remind_at__gte=timezone.now()
            ).order_by('remind_at'),
            to_attr='upcoming_reminders'
        )
    ).get(id=note_id, user=user)


def get_pinned_notes(user, limit=5):
    return Note.objects.filter(
        user=user, is_pinned=True, is_archived=False
    ).select_related('notebook').prefetch_related('tags')[:limit]


def get_user_notebooks(user):
    return Notebook.objects.filter(user=user).annotate(
        note_count=Count('notes', filter=Q(notes__is_archived=False))
    ).order_by('-is_default', 'title')


def get_user_tags(user):
    return Tag.objects.filter(user=user).annotate(
        note_count=Count('notes', filter=Q(notes__is_archived=False))
    ).order_by('name')


def get_user_todo_lists(user):
    return TodoList.objects.filter(user=user).annotate(
        total_items=Count('items'),
        done_items=Count('items', filter=Q(items__is_done=True))
    ).order_by('is_completed', '-created_at')


def get_shared_todo_lists(user):
    return TodoList.objects.filter(shared_with=user).annotate(
        total_items=Count('items'),
        done_items=Count('items', filter=Q(items__is_done=True))
    ).select_related('user').order_by('is_completed', '-created_at')


def get_todo_list_detail(user, pk):
    try:
        return TodoList.objects.prefetch_related(
            'items', 'shared_with'
        ).get(Q(user=user) | Q(shared_with=user), pk=pk)
    except TodoList.DoesNotExist:
        return None


def get_user_shopping_lists(user):
    return ShoppingList.objects.filter(user=user).annotate(
        total_items=Count('items'),
        pending_items=Count('items', filter=Q(items__is_purchased=False))
    ).order_by('-created_at')


def get_shared_shopping_lists(user):
    return ShoppingList.objects.filter(shared_with=user).annotate(
        total_items=Count('items'),
        pending_items=Count('items', filter=Q(items__is_purchased=False))
    ).select_related('user').order_by('-created_at')


def get_shopping_list_detail(user, pk):
    try:
        return ShoppingList.objects.prefetch_related(
            'items', 'shared_with'
        ).get(Q(user=user) | Q(shared_with=user), pk=pk)
    except ShoppingList.DoesNotExist:
        return None


def get_pending_reminders():
    return Reminder.objects.filter(
        is_sent=False, remind_at__lte=timezone.now()
    ).select_related('note__user')
```

```python title="hello_app/services.py"
"""
services.py — INSERT / UPDATE / DELETE with business logic.

Детально про services і транзакції — урок 45 і крок 3 Django-книги.
"""
from django.db import transaction
from django.db.models import F, Max

from .models import Note, Notebook, Tag, TodoList, TodoItem, ShoppingList, ShopItem, Reminder


def create_note(*, user, title, content='', notebook=None, priority=1, is_pinned=False, tag_ids=None):
    with transaction.atomic():
        note = Note.objects.create(
            user=user, title=title, content=content, notebook=notebook, priority=priority,
            is_pinned=is_pinned,
        )
        if tag_ids:
            valid_tags = Tag.objects.filter(id__in=tag_ids, user=user)
            note.tags.set(valid_tags)
    return note


def update_note(note, *, title=None, content=None, priority=None,
                notebook=None, is_pinned=None, tag_ids=None):
    changed_fields = []
    if title is not None:
        note.title = title
        changed_fields.append('title')
    if content is not None:
        note.content = content
        changed_fields.append('content')
    if priority is not None:
        note.priority = priority
        changed_fields.append('priority')
    if is_pinned is not None:
        note.is_pinned = is_pinned
        changed_fields.append('is_pinned')
    if notebook is not None:
        note.notebook = notebook
        changed_fields.append('notebook')
    if changed_fields:
        note.save(update_fields=changed_fields)
    if tag_ids is not None:
        valid_tags = Tag.objects.filter(id__in=tag_ids, user=note.user)
        note.tags.set(valid_tags)
    return note


def delete_note(note):
    note.delete()


def toggle_pin_note(note):
    Note.objects.filter(pk=note.pk).update(is_pinned=~F('is_pinned'))
    note.refresh_from_db(fields=['is_pinned'])
    return note


def archive_note(note):
    Note.objects.filter(pk=note.pk).update(is_archived=True)


def create_notebook(*, user, title, color='#4A90E2', is_default=False):
    with transaction.atomic():
        if is_default:
            Notebook.objects.filter(user=user, is_default=True).update(is_default=False)
        return Notebook.objects.create(user=user, title=title, color=color, is_default=is_default)


def update_notebook(notebook, *, title, description='', color, is_default):
    with transaction.atomic():
        if is_default and not notebook.is_default:
            Notebook.objects.filter(
                user=notebook.user, is_default=True
            ).exclude(pk=notebook.pk).update(is_default=False)
        notebook.title = title
        notebook.description = description
        notebook.color = color
        notebook.is_default = is_default
        notebook.save(update_fields=['title', 'description', 'color', 'is_default'])
    return notebook


def delete_notebook(notebook):
    notebook.delete()


def create_or_get_tag(*, user, name, color='#808080'):
    tag, created = Tag.objects.get_or_create(
        user=user,
        name=name.lower().strip(),
        defaults={'color': color}
    )
    return tag, created


# ─── TodoList ────────────────────────────────────────────────────────────────

def create_todo_list(*, user, title, description=''):
    return TodoList.objects.create(user=user, title=title, description=description)


def update_todo_list(todo_list, *, title, description=''):
    todo_list.title = title
    todo_list.description = description
    todo_list.save(update_fields=['title', 'description'])
    return todo_list


def delete_todo_list(todo_list):
    todo_list.delete()


def complete_todo_list(todo_list):
    with transaction.atomic():
        todo_list.items.filter(is_done=False).update(is_done=True)
        todo_list.is_completed = True
        todo_list.save(update_fields=['is_completed'])


def share_todo_list(todo_list, username):
    from django.contrib.auth.models import User
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return False, f'Користувача «{username}» не знайдено.'
    if user == todo_list.user:
        return False, 'Не можна поділитись із собою.'
    todo_list.shared_with.add(user)
    return True, ''


def unshare_todo_list(todo_list, username):
    from django.contrib.auth.models import User
    try:
        user = User.objects.get(username=username)
        todo_list.shared_with.remove(user)
    except User.DoesNotExist:
        pass


# ─── TodoItem ────────────────────────────────────────────────────────────────

def add_todo_item(todo_list, *, text, due_date=None):
    max_pos = todo_list.items.aggregate(m=Max('order_position'))['m'] or 0
    return TodoItem.objects.create(
        todo_list=todo_list,
        text=text,
        due_date=due_date,
        order_position=max_pos + 1,
    )


def toggle_todo_item(item):
    TodoItem.objects.filter(pk=item.pk).update(is_done=~F('is_done'))
    item.refresh_from_db(fields=['is_done'])
    return item


def delete_todo_item(item):
    item.delete()


# ─── ShoppingList ─────────────────────────────────────────────────────────────

def create_shopping_list(*, user, title, store_name=''):
    return ShoppingList.objects.create(user=user, title=title, store_name=store_name)


def update_shopping_list(shopping_list, *, title, store_name=''):
    shopping_list.title = title
    shopping_list.store_name = store_name
    shopping_list.save(update_fields=['title', 'store_name'])
    return shopping_list


def delete_shopping_list(shopping_list):
    shopping_list.delete()


def share_shopping_list(shopping_list, username):
    from django.contrib.auth.models import User
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return False, f'Користувача «{username}» не знайдено.'
    if user == shopping_list.user:
        return False, 'Не можна поділитись із собою.'
    shopping_list.shared_with.add(user)
    return True, ''


def unshare_shopping_list(shopping_list, username):
    from django.contrib.auth.models import User
    try:
        user = User.objects.get(username=username)
        shopping_list.shared_with.remove(user)
    except User.DoesNotExist:
        pass


# ─── ShopItem ────────────────────────────────────────────────────────────────

def add_shop_item(shopping_list, *, name, quantity=1, unit='шт', estimated_price=None):
    return ShopItem.objects.create(
        shopping_list=shopping_list,
        name=name,
        quantity=quantity,
        unit=unit,
        estimated_price=estimated_price,
    )


def toggle_shop_item_purchased(item):
    ShopItem.objects.filter(pk=item.pk).update(is_purchased=~F('is_purchased'))
    item.refresh_from_db(fields=['is_purchased'])
    return item


def delete_shop_item(item):
    item.delete()


# ─── Reminder ────────────────────────────────────────────────────────────────

def create_reminder(*, note, remind_at, message='', repeat_pattern='none'):
    return Reminder.objects.create(
        note=note,
        remind_at=remind_at,
        message=message,
        repeat_pattern=repeat_pattern,
    )


def delete_reminder(reminder):
    reminder.delete()
```

### С8 — Форми: `hello_app/forms.py` (ядро уроку)

Кожна форма описує свій вигляд у `self.helper = FormHelper()` + `Layout(...)`. Шаблон потім робить лише `{% crispy form %}`.

- `NoteForm` — три `Fieldset`, `Row`/`Column` для пріоритету й записника; `__init__(user=...)` фільтрує записники й теги лише цього користувача.
- `NotebookForm`, `TagForm` (з `clean_name` — назва тегу в нижньому регістрі), `TodoListForm`, `ShoppingListForm`, `ReminderForm`, `ShareForm`.
- `TodoItemForm` і `ShopItemForm` мають `form_tag = False` — crispy не малює власний `<form>`, бо форма вбудована в сторінку деталей.

```python title="hello_app/forms.py"
"""
forms.py — Django Forms з Crispy Bootstrap5

════════════════════════════════════════════════════════════════════
ПІДХІД ЦЬОГО ПРОЄКТУ: Crispy Forms (Рівень 3)
════════════════════════════════════════════════════════════════════

  forms.py:   FormHelper + Layout (Python tree) ← ЦЕЙ ФАЙЛ
  Template:   {% crispy form %} — 1 рядок!
  Результат:  Bootstrap5 styled + custom layout + автоматичні errors

  Порівняння Рівень 1/2/3 — дивись note_form.html коментарі та README.md §03.

════════════════════════════════════════════════════════════════════
ЩО ТАКЕ FormHelper?
════════════════════════════════════════════════════════════════════

FormHelper — об'єкт що описує:
  1. Атрибути <form> тегу (method, id, class, action)
  2. Layout форми (структуру полів у Bootstrap Grid)
  3. Поведінку рендерингу (form_tag=True, include_media=True)

FormHelper НЕ впливає на:
  - Валідацію (is_valid() працює так само)
  - cleaned_data (не змінюється)
  - Бізнес-логіку

Layout — Python-дерево що описує візуальну структуру:
  Layout(
      Fieldset('заголовок секції',
          Row(Column('поле1', col), Column('поле2', col)),
          Field('поле3', placeholder='...'),
      ),
      Submit('submit', 'Зберегти'),
  )
  → crispy рендерить відповідний Bootstrap5 HTML автоматично
"""

from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import (
    Layout, Submit, Row, Column, Fieldset, HTML, Div, Field
)
from .models import Note, Notebook, Tag, TodoList, ShoppingList, Reminder


# ─────────────────────────────────────────────────────────────────────────────
# NOTE FORM — Crispy Bootstrap5 Version
# ─────────────────────────────────────────────────────────────────────────────

class NoteForm(forms.ModelForm):
    """
    NoteForm з FormHelper та Layout.

    Використовується в: note_create, note_edit.
    FormHelper + Layout описує структуру форми у Python — шаблон містить лише {% crispy form %}.

    BEFORE (django_bootstrap_project, Tier 2): виглядало так:
      class Meta:
          widgets = {
              'title': forms.TextInput(attrs={'class': 'form-control', ...}),
              'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 8}),
              'priority': forms.Select(attrs={'class': 'form-select'}),
              ...  # кожне поле вручну!
          }
      # Шаблон: 60+ рядків Bootstrap HTML

    AFTER (цей файл): FormHelper + Layout
      self.helper.layout = Layout(...)  # Python, не HTML
      # Шаблон: {% crispy form %}  → 1 рядок!
    """

    class Meta:
        model = Note
        # user, created_at, updated_at, is_archived — НЕ тут (security!)
        fields = ['title', 'content', 'priority', 'notebook', 'tags', 'is_pinned']
        labels = {
            'title': 'Заголовок',
            'content': 'Зміст',
            'priority': 'Пріоритет',
            'notebook': 'Записник',
            'tags': 'Теги',
            'is_pinned': 'Закріпити нотатку',
        }
        help_texts = {
            'notebook': 'Залиш порожнім — нотатка буде без записника.',
            'tags': 'Можна обрати кілька тегів.',
            'is_pinned': 'Закріплені нотатки відображаються першими.',
        }
        # NOTE: No widgets.attrs here!
        # crispy handles Bootstrap classes automatically via CRISPY_TEMPLATE_PACK = "bootstrap5"

    def __init__(self, *args, user=None, **kwargs):
        """
        Security + crispy FormHelper setup.

        user= parameter filters notebook/tags queryset to THIS user only.
        Alice не побачить записники Bob'а у своєму dropdown.
        """
        super().__init__(*args, **kwargs)

        # ── Security: filter FK/M:N by user ─────────────────────────────────
        if user is not None:
            self.fields['notebook'].queryset = Notebook.objects.filter(user=user)
            self.fields['tags'].queryset = Tag.objects.filter(user=user)
        else:
            self.fields['notebook'].queryset = Notebook.objects.none()
            self.fields['tags'].queryset = Tag.objects.none()

        self.fields['notebook'].empty_label = '── Без записника ──'
        self.fields['notebook'].required = False

        # ── Crispy FormHelper ────────────────────────────────────────────────
        # This replaces ALL widget attrs AND all Bootstrap HTML in the template
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_id = 'note-form'

        # Layout = Python tree → crispy renders Bootstrap5 HTML
        self.helper.layout = Layout(
            # Fieldset → <fieldset><legend>Основна інформація</legend>...</fieldset>
            Fieldset(
                'Основна інформація',
                # Field with extra HTML attrs (replaces widget attrs)
                Field('title', placeholder='Назва нотатки...', autofocus=True),
                # Row + Column → Bootstrap .row .col-md-4 .col-md-8
                Row(
                    Column('priority', css_class='col-md-4'),
                    Column('notebook', css_class='col-md-8'),
                ),
            ),
            Fieldset(
                'Зміст нотатки',
                Field('content', rows=4, placeholder='Текст нотатки...'),
            ),
            Fieldset(
                'Теги та параметри',
                Field('tags', size=3),  # size=3 обмежує висоту multi-select
                Div(
                    Field('is_pinned'),
                    css_class='form-check mt-2',
                ),
            ),
            # HTML — вставляє довільний HTML (без escaping!)
            HTML('<hr class="my-4">'),
            # Submit → <button type="submit" class="btn btn-primary me-2">
            Submit('submit', 'Зберегти нотатку', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )


# ─────────────────────────────────────────────────────────────────────────────
# NOTEBOOK FORM — Crispy Bootstrap5 Version
# ─────────────────────────────────────────────────────────────────────────────

class NotebookForm(forms.ModelForm):
    """
    NotebookForm з FormHelper.

    Демонструє color picker та is_default checkbox з crispy layout.
    """

    class Meta:
        model = Notebook
        fields = ['title', 'description', 'color', 'is_default']
        labels = {
            'title': 'Назва записника',
            'description': 'Опис',
            'color': 'Колір записника',
            'is_default': 'Записник за замовчуванням',
        }
        help_texts = {
            'is_default': 'Нові нотатки автоматично потраплятимуть у цей записник.',
            'color': 'Виберіть колір для візуальної ідентифікації записника.',
        }
        widgets = {
            # HTML5 color picker — crispy respects widget type but adds Bootstrap classes
            'color': forms.TextInput(attrs={'type': 'color'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Field('title', placeholder='Назва записника...', autofocus=True),
            Row(
                Column(Field('color'), css_class='col-md-3'),
                Column('description', css_class='col-md-9'),
            ),
            Div(
                Field('is_default'),
                css_class='form-check my-2',
            ),
            HTML('<hr class="my-4">'),
            Submit('submit', 'Зберегти', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )


# ─────────────────────────────────────────────────────────────────────────────
# TAG FORM — Crispy Bootstrap5 Version
# ─────────────────────────────────────────────────────────────────────────────

class TagForm(forms.ModelForm):
    """
    TagForm з FormHelper та кастомною валідацією clean_name().
    """

    class Meta:
        model = Tag
        fields = ['name', 'color']
        labels = {'name': 'Назва тегу', 'color': 'Колір'}
        help_texts = {
            'name': 'Маленькі літери без пробілів. Наприклад: python, важливе, робота',
        }
        widgets = {
            'color': forms.TextInput(attrs={'type': 'color'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column(Field('name', placeholder='python, django, work...', autofocus=True),
                       css_class='col-md-9'),
                Column(Field('color'), css_class='col-md-3'),
            ),
            HTML('<hr class="my-4">'),
            Submit('submit', 'Створити тег', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )

    def clean_name(self):
        """Normalize: '  Python  ' → 'python'"""
        name = self.cleaned_data['name']
        normalized = name.lower().strip()
        if not normalized:
            raise forms.ValidationError("Назва тегу не може бути порожньою.")
        return normalized




class TodoListForm(forms.ModelForm):
    class Meta:
        model = TodoList
        fields = ['title', 'description']
        labels = {'title': 'Назва списку', 'description': 'Опис'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Field('title', placeholder='Список справ на тиждень...', autofocus=True),
            Field('description', rows=2, placeholder="Необов'язковий опис..."),
            HTML('<hr class="my-3">'),
            Submit('submit', 'Зберегти', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )


class TodoItemForm(forms.Form):
    text = forms.CharField(
        max_length=500,
        label='Завдання',
        widget=forms.TextInput(attrs={'placeholder': 'Нове завдання...', 'autofocus': True}),
    )
    due_date = forms.DateField(
        required=False,
        label='Термін',
        widget=forms.DateInput(attrs={'type': 'date'}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Row(
                Column(Field('text', placeholder='Нове завдання...'),
                       css_class='col-md-7'),
                Column(Field('due_date'), css_class='col-md-3'),
                Column(
                    HTML('<label class="form-label">&nbsp;</label>'),
                    Submit('submit', '+ Додати', css_class='btn btn-primary w-100'),
                    css_class='col-md-2',
                ),
            ),
        )


# ─────────────────────────────────────────────────────────────────────────────
# SHOPPING FORMS
# ─────────────────────────────────────────────────────────────────────────────

class ShoppingListForm(forms.ModelForm):
    class Meta:
        model = ShoppingList
        fields = ['title', 'store_name']
        labels = {'title': 'Назва списку', 'store_name': 'Магазин'}
        help_texts = {'store_name': "Наприклад: АТБ, Сільпо (необов'язково)"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Field('title', placeholder='Список на вихідні...', autofocus=True),
            Field('store_name', placeholder='АТБ, Сільпо...'),
            HTML('<hr class="my-3">'),
            Submit('submit', 'Зберегти', css_class='btn btn-primary me-2'),
            HTML('<a href="javascript:history.back()" class="btn btn-outline-secondary">Скасувати</a>'),
        )


class ShopItemForm(forms.Form):
    name = forms.CharField(max_length=200, label='Товар')
    quantity = forms.DecimalField(
        max_digits=8, decimal_places=2, initial=1, min_value=0.01,
        label='Кількість',
    )
    unit = forms.ChoiceField(
        choices=[('шт', 'шт'), ('кг', 'кг'), ('л', 'л'), ('г', 'г')],
        initial='шт', label='Од.',
    )
    estimated_price = forms.DecimalField(
        max_digits=10, decimal_places=2, required=False,
        label='Ціна ₴',
        min_value=0,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_tag = False
        self.helper.form_show_labels = False
        self.helper.layout = Layout(
            Row(
                Column(Field('name', placeholder='Молоко...'), css_class='col-md-4'),
                Column(Field('quantity'), css_class='col-md-2'),
                Column(Field('unit'), css_class='col-md-2'),
                Column(Field('estimated_price', placeholder='₴'), css_class='col-md-2'),
                Column(
                    HTML('<label class="form-label">&nbsp;</label>'),
                    Submit('submit', '+ Додати', css_class='btn btn-primary w-100'),
                    css_class='col-md-2',
                ),
            ),
        )


# ─────────────────────────────────────────────────────────────────────────────
# REMINDER FORM
# ─────────────────────────────────────────────────────────────────────────────

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ['remind_at', 'message', 'repeat_pattern']
        labels = {
            'remind_at': 'Дата і час',
            'message': 'Повідомлення',
            'repeat_pattern': 'Повторення',
        }
        widgets = {
            'remind_at': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column(Field('remind_at'), css_class='col-md-4'),
                Column(Field('repeat_pattern'), css_class='col-md-3'),
                Column(Field('message', placeholder='Текст нагадування...'),
                       css_class='col-md-5'),
            ),
            Submit('submit', '+ Додати нагадування', css_class='btn btn-outline-primary btn-sm'),
        )


# ─────────────────────────────────────────────────────────────────────────────
# SHARE FORM
# ─────────────────────────────────────────────────────────────────────────────

class ShareForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        label="Ім'я користувача",
        widget=forms.TextInput(attrs={'placeholder': 'username...', 'autofocus': True}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column(Field('username'), css_class='col-md-8'),
                Column(
                    HTML('<label class="form-label">&nbsp;</label>'),
                    Submit('submit', 'Поділитись', css_class='btn btn-primary w-100'),
                    css_class='col-md-4',
                ),
            ),
        )
```

### С9 — Context processor: `hello_app/context_processors.py`

Функція, яку Django викликає для **кожного** `render()`. Її словник додається до контексту будь-якого шаблону — так sidebar отримує записники, теги й лічильники без жодного рядка у view. Зареєстрована в `settings.py` (крок С3).

```python title="hello_app/context_processors.py"
"""
context_processors.py — глобальні змінні шаблону

Sidebar data (notebooks + tags) available in every template.
Без цього треба передавати в кожному view — порушення DRY.

Детальна документація: ADVANCED_TEMPLATES.md §1
"""
from django.db import OperationalError
from django.db.models import Q
from .selectors import get_user_notebooks, get_user_tags
from .models import TodoList, ShoppingList


def sidebar_context(request):
    """Notebooks, tags, todo/shopping counts — injected into every template context."""
    if not request.user.is_authenticated:
        return {
            'sidebar_notebooks': [],
            'sidebar_tags': [],
            'sidebar_todo_count': 0,
            'sidebar_shopping_count': 0,
        }

    user = request.user
    try:
        todo_count = TodoList.objects.filter(
            Q(user=user) | Q(shared_with=user), is_completed=False
        ).distinct().count()
        shopping_count = ShoppingList.objects.filter(
            Q(user=user) | Q(shared_with=user)
        ).distinct().count()
    except OperationalError:
        todo_count = 0
        shopping_count = 0

    return {
        'sidebar_notebooks': get_user_notebooks(user),
        'sidebar_tags': get_user_tags(user),
        'sidebar_todo_count': todo_count,
        'sidebar_shopping_count': shopping_count,
    }
```

### С10 — View: `hello_app/views.py`

Тонкі view: прочитати запит → викликати selector/service → `render` або `redirect`. Усі сторінки, крім головної й реєстрації, під `@login_required`. Шаблон PRG (POST → redirect → GET) і `messages` — як у `django_bootstrap_project`.

```python title="hello_app/views.py"
"""
views.py — HTTP шар (тільки request/response).

Тонкі view функції — вся логіка делегована selectors/services.
Деталі архітектурних патернів — урок 45 і крок 3 Django-книги.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

from .models import Note, Tag, Notebook, TodoList, TodoItem, ShoppingList, ShopItem, Reminder
from .forms import (
    NoteForm, NotebookForm, TagForm,
    TodoListForm, TodoItemForm, ShoppingListForm, ShopItemForm,
    ReminderForm, ShareForm,
)
from . import selectors, services


# ─────────────────────────────────────────────────────────────────────────────
# PUBLIC VIEWS
# ─────────────────────────────────────────────────────────────────────────────

def index(request):
    if request.user.is_authenticated:
        return redirect('hello_app:note_list')
    return render(request, 'hello_app/index.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('hello_app:note_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'✅ Акаунт «{user.username}» створено!')
            return redirect('hello_app:note_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


# ─────────────────────────────────────────────────────────────────────────────
# NOTE VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def note_list(request):
    search = request.GET.get('q', '').strip()
    tag_id = request.GET.get('tag')
    notebook_id = request.GET.get('notebook')

    tag = None
    if tag_id:
        try:
            tag = Tag.objects.get(id=int(tag_id), user=request.user)
        except (Tag.DoesNotExist, ValueError):
            pass

    notebook = None
    if notebook_id:
        try:
            notebook = Notebook.objects.get(id=int(notebook_id), user=request.user)
        except (Notebook.DoesNotExist, ValueError):
            pass

    notes = selectors.get_user_notes(
        request.user,
        search=search or None,
        tag=tag,
        notebook=notebook,
    )
    notebooks = selectors.get_user_notebooks(request.user)
    tags = selectors.get_user_tags(request.user)

    return render(request, 'hello_app/note_list.html', {
        'notes': notes,
        'notebooks': notebooks,
        'tags': tags,
        'search': search,
        'active_tag': tag,
        'active_notebook': notebook,
    })


@login_required
def note_detail(request, pk):
    try:
        note = selectors.get_note_detail(request.user, pk)
    except Note.DoesNotExist:
        raise Http404("Нотатку не знайдено")

    from django.urls import reverse
    reminder_form = ReminderForm()
    reminder_form.helper.form_action = reverse('hello_app:reminder_create', args=[pk])

    return render(request, 'hello_app/note_detail.html', {
        'note': note,
        'reminder_form': reminder_form,
    })


@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, user=request.user)
        if form.is_valid():
            tags = form.cleaned_data.get('tags')
            tag_ids = [t.id for t in tags] if tags else None
            note = services.create_note(
                user=request.user,
                title=form.cleaned_data['title'],
                content=form.cleaned_data.get('content', ''),
                priority=form.cleaned_data.get('priority', 1),
                notebook=form.cleaned_data.get('notebook'),
                is_pinned=form.cleaned_data.get('is_pinned', False),
                tag_ids=tag_ids,
            )
            messages.success(request, f'✅ Нотатку "{note.title}" створено!')
            return redirect('hello_app:note_detail', pk=note.pk)
    else:
        form = NoteForm(user=request.user)

    return render(request, 'hello_app/note_form.html', {
        'form': form,
        'title': 'Нова нотатка',
        'action': 'Створити',
    })


@login_required
def note_edit(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note, user=request.user)
        if form.is_valid():
            tags = form.cleaned_data.get('tags')
            tag_ids = [t.id for t in tags] if tags else []
            services.update_note(
                note,
                title=form.cleaned_data['title'],
                content=form.cleaned_data.get('content', ''),
                priority=form.cleaned_data.get('priority', note.priority),
                notebook=form.cleaned_data.get('notebook'),
                is_pinned=form.cleaned_data.get('is_pinned', note.is_pinned),
                tag_ids=tag_ids,
            )
            messages.success(request, f'✅ Нотатку "{note.title}" оновлено!')
            return redirect('hello_app:note_detail', pk=note.pk)
    else:
        form = NoteForm(instance=note, user=request.user)

    return render(request, 'hello_app/note_form.html', {
        'form': form,
        'note': note,
        'title': f'Редагувати: {note.title}',
        'action': 'Зберегти зміни',
    })


@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        title = note.title
        services.delete_note(note)
        messages.warning(request, f'🗑️ Нотатку "{title}" видалено.')
        return redirect('hello_app:note_list')

    return render(request, 'hello_app/note_confirm_delete.html', {'note': note})


# ─────────────────────────────────────────────────────────────────────────────
# NOTEBOOK VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def notebook_list(request):
    notebooks = selectors.get_user_notebooks(request.user)
    return render(request, 'hello_app/notebook_list.html', {'notebooks': notebooks})


@login_required
def notebook_create(request):
    if request.method == 'POST':
        form = NotebookForm(request.POST)
        if form.is_valid():
            notebook = services.create_notebook(
                user=request.user,
                title=form.cleaned_data['title'],
                color=form.cleaned_data.get('color', '#4A90E2'),
                is_default=form.cleaned_data.get('is_default', False),
            )
            if form.cleaned_data.get('description'):
                notebook.description = form.cleaned_data['description']
                notebook.save(update_fields=['description'])
            messages.success(request, f'Записник "{notebook.title}" створено!')
            return redirect('hello_app:notebook_list')
    else:
        form = NotebookForm()

    return render(request, 'hello_app/notebook_form.html', {
        'form': form, 'title': 'Новий записник', 'action': 'Створити'
    })


@login_required
def notebook_edit(request, pk):
    notebook = get_object_or_404(Notebook, pk=pk, user=request.user)

    if request.method == 'POST':
        form = NotebookForm(request.POST, instance=notebook)
        if form.is_valid():
            services.update_notebook(
                notebook,
                title=form.cleaned_data['title'],
                description=form.cleaned_data.get('description', ''),
                color=form.cleaned_data.get('color', '#4A90E2'),
                is_default=form.cleaned_data.get('is_default', False),
            )
            messages.success(request, f'Записник "{notebook.title}" оновлено!')
            return redirect('hello_app:notebook_list')
    else:
        form = NotebookForm(instance=notebook)

    return render(request, 'hello_app/notebook_form.html', {
        'form': form, 'notebook': notebook,
        'title': f'Редагувати: {notebook.title}', 'action': 'Зберегти'
    })


@login_required
def notebook_delete(request, pk):
    notebook = get_object_or_404(Notebook, pk=pk, user=request.user)

    if request.method == 'POST':
        title = notebook.title
        note_count = notebook.notes.count()
        services.delete_notebook(notebook)
        messages.warning(
            request,
            f'Записник "{title}" видалено. {note_count} нотаток стали без записника.'
        )
        return redirect('hello_app:notebook_list')

    return render(request, 'hello_app/notebook_confirm_delete.html', {
        'notebook': notebook, 'note_count': notebook.notes.count()
    })


# ─────────────────────────────────────────────────────────────────────────────
# TAG VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def tag_create(request):
    next_url = request.GET.get('next') or request.POST.get('next') or 'hello_app:note_create'

    if request.method == 'POST':
        form = TagForm(request.POST)
        if form.is_valid():
            tag, created = services.create_or_get_tag(
                user=request.user,
                name=form.cleaned_data['name'],
                color=form.cleaned_data.get('color', '#808080'),
            )
            if created:
                messages.success(request, f'✅ Тег "#{tag.name}" створено!')
            else:
                messages.info(request, f'ℹ️ Тег "#{tag.name}" вже існує.')
            return redirect(next_url)
    else:
        initial = {}
        if request.GET.get('name'):
            initial['name'] = request.GET.get('name')
        form = TagForm(initial=initial)

    return render(request, 'hello_app/tag_form.html', {
        'form': form, 'title': 'Новий тег', 'action': 'Створити', 'next': next_url
    })


# ─────────────────────────────────────────────────────────────────────────────
# TODO VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def todo_list_list(request):
    todo_lists = selectors.get_user_todo_lists(request.user)
    shared_lists = selectors.get_shared_todo_lists(request.user)
    return render(request, 'hello_app/todo_list.html', {
        'todo_lists': todo_lists,
        'shared_lists': shared_lists,
    })


@login_required
def todo_list_create(request):
    if request.method == 'POST':
        form = TodoListForm(request.POST)
        if form.is_valid():
            todo = services.create_todo_list(
                user=request.user,
                title=form.cleaned_data['title'],
                description=form.cleaned_data.get('description', ''),
            )
            messages.success(request, f'✅ Список «{todo.title}» створено!')
            return redirect('hello_app:todo_detail', pk=todo.pk)
    else:
        form = TodoListForm()
    return render(request, 'hello_app/todo_form.html', {
        'form': form, 'title': 'Новий список справ', 'action': 'Створити',
    })


@login_required
def todo_list_detail(request, pk):
    todo = selectors.get_todo_list_detail(request.user, pk)
    if todo is None:
        raise Http404
    item_form = TodoItemForm()
    return render(request, 'hello_app/todo_detail.html', {
        'todo': todo,
        'item_form': item_form,
        'is_owner': todo.user == request.user,
    })


@login_required
def todo_list_edit(request, pk):
    todo = get_object_or_404(TodoList, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TodoListForm(request.POST, instance=todo)
        if form.is_valid():
            services.update_todo_list(
                todo,
                title=form.cleaned_data['title'],
                description=form.cleaned_data.get('description', ''),
            )
            messages.success(request, f'✅ Список «{todo.title}» оновлено!')
            return redirect('hello_app:todo_detail', pk=todo.pk)
    else:
        form = TodoListForm(instance=todo)
    return render(request, 'hello_app/todo_form.html', {
        'form': form, 'todo': todo, 'title': f'Редагувати: {todo.title}', 'action': 'Зберегти',
    })


@login_required
def todo_list_delete(request, pk):
    todo = get_object_or_404(TodoList, pk=pk, user=request.user)
    if request.method == 'POST':
        title = todo.title
        services.delete_todo_list(todo)
        messages.warning(request, f'🗑️ Список «{title}» видалено.')
        return redirect('hello_app:todo_list')
    return render(request, 'hello_app/todo_confirm_delete.html', {'todo': todo})


@login_required
def todo_item_add(request, list_pk):
    todo = selectors.get_todo_list_detail(request.user, list_pk)
    if todo is None:
        raise Http404
    if request.method == 'POST':
        form = TodoItemForm(request.POST)
        if form.is_valid():
            services.add_todo_item(
                todo,
                text=form.cleaned_data['text'],
                due_date=form.cleaned_data.get('due_date'),
            )
    return redirect('hello_app:todo_detail', pk=list_pk)


@login_required
def todo_item_toggle(request, pk):
    item = get_object_or_404(TodoItem, pk=pk)
    todo = item.todo_list
    if todo.user != request.user and not todo.shared_with.filter(pk=request.user.pk).exists():
        raise Http404
    if request.method == 'POST':
        services.toggle_todo_item(item)
    return redirect('hello_app:todo_detail', pk=todo.pk)


@login_required
def todo_item_delete(request, pk):
    item = get_object_or_404(TodoItem, pk=pk, todo_list__user=request.user)
    list_pk = item.todo_list_id
    if request.method == 'POST':
        services.delete_todo_item(item)
    return redirect('hello_app:todo_detail', pk=list_pk)


@login_required
def todo_list_share(request, pk):
    todo = get_object_or_404(TodoList, pk=pk, user=request.user)
    error = None
    if request.method == 'POST':
        form = ShareForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            if request.POST.get('action') == 'remove':
                services.unshare_todo_list(todo, username)
                messages.success(request, f'Доступ для «{username}» скасовано.')
            else:
                ok, msg = services.share_todo_list(todo, username)
                if ok:
                    messages.success(request, f'✅ Список поділено з «{username}».')
                else:
                    error = msg
    else:
        form = ShareForm()
    return render(request, 'hello_app/share_form.html', {
        'form': form, 'obj': todo, 'obj_type': 'todo',
        'shared_with': todo.shared_with.all(), 'error': error,
    })


# ─────────────────────────────────────────────────────────────────────────────
# SHOPPING VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def shopping_list_list(request):
    shopping_lists = selectors.get_user_shopping_lists(request.user)
    shared_lists = selectors.get_shared_shopping_lists(request.user)
    return render(request, 'hello_app/shopping_list.html', {
        'shopping_lists': shopping_lists,
        'shared_lists': shared_lists,
    })


@login_required
def shopping_list_create(request):
    if request.method == 'POST':
        form = ShoppingListForm(request.POST)
        if form.is_valid():
            sl = services.create_shopping_list(
                user=request.user,
                title=form.cleaned_data['title'],
                store_name=form.cleaned_data.get('store_name', ''),
            )
            messages.success(request, f'✅ Список покупок «{sl.title}» створено!')
            return redirect('hello_app:shopping_detail', pk=sl.pk)
    else:
        form = ShoppingListForm()
    return render(request, 'hello_app/shopping_form.html', {
        'form': form, 'title': 'Новий список покупок', 'action': 'Створити',
    })


@login_required
def shopping_list_detail(request, pk):
    sl = selectors.get_shopping_list_detail(request.user, pk)
    if sl is None:
        raise Http404
    item_form = ShopItemForm()
    total_price = sum(
        (i.estimated_price or 0) * i.quantity
        for i in sl.items.all()
        if not i.is_purchased
    )
    return render(request, 'hello_app/shopping_detail.html', {
        'sl': sl,
        'item_form': item_form,
        'total_price': total_price,
        'is_owner': sl.user == request.user,
    })


@login_required
def shopping_list_edit(request, pk):
    sl = get_object_or_404(ShoppingList, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ShoppingListForm(request.POST, instance=sl)
        if form.is_valid():
            services.update_shopping_list(
                sl,
                title=form.cleaned_data['title'],
                store_name=form.cleaned_data.get('store_name', ''),
            )
            messages.success(request, f'✅ Список «{sl.title}» оновлено!')
            return redirect('hello_app:shopping_detail', pk=sl.pk)
    else:
        form = ShoppingListForm(instance=sl)
    return render(request, 'hello_app/shopping_form.html', {
        'form': form, 'sl': sl, 'title': f'Редагувати: {sl.title}', 'action': 'Зберегти',
    })


@login_required
def shopping_list_delete(request, pk):
    sl = get_object_or_404(ShoppingList, pk=pk, user=request.user)
    if request.method == 'POST':
        title = sl.title
        services.delete_shopping_list(sl)
        messages.warning(request, f'🗑️ Список «{title}» видалено.')
        return redirect('hello_app:shopping_list')
    return render(request, 'hello_app/shopping_confirm_delete.html', {'sl': sl})


@login_required
def shop_item_add(request, list_pk):
    sl = selectors.get_shopping_list_detail(request.user, list_pk)
    if sl is None:
        raise Http404
    if request.method == 'POST':
        form = ShopItemForm(request.POST)
        if form.is_valid():
            services.add_shop_item(
                sl,
                name=form.cleaned_data['name'],
                quantity=form.cleaned_data.get('quantity', 1),
                unit=form.cleaned_data.get('unit', 'шт'),
                estimated_price=form.cleaned_data.get('estimated_price'),
            )
    return redirect('hello_app:shopping_detail', pk=list_pk)


@login_required
def shop_item_toggle(request, pk):
    item = get_object_or_404(ShopItem, pk=pk)
    sl = item.shopping_list
    if sl.user != request.user and not sl.shared_with.filter(pk=request.user.pk).exists():
        raise Http404
    if request.method == 'POST':
        services.toggle_shop_item_purchased(item)
    return redirect('hello_app:shopping_detail', pk=sl.pk)


@login_required
def shop_item_delete(request, pk):
    item = get_object_or_404(ShopItem, pk=pk, shopping_list__user=request.user)
    list_pk = item.shopping_list_id
    if request.method == 'POST':
        services.delete_shop_item(item)
    return redirect('hello_app:shopping_detail', pk=list_pk)


@login_required
def shopping_list_share(request, pk):
    sl = get_object_or_404(ShoppingList, pk=pk, user=request.user)
    error = None
    if request.method == 'POST':
        form = ShareForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            if request.POST.get('action') == 'remove':
                services.unshare_shopping_list(sl, username)
                messages.success(request, f'Доступ для «{username}» скасовано.')
            else:
                ok, msg = services.share_shopping_list(sl, username)
                if ok:
                    messages.success(request, f'✅ Список поділено з «{username}».')
                else:
                    error = msg
    else:
        form = ShareForm()
    return render(request, 'hello_app/share_form.html', {
        'form': form, 'obj': sl, 'obj_type': 'shopping',
        'shared_with': sl.shared_with.all(), 'error': error,
    })


# ─────────────────────────────────────────────────────────────────────────────
# REMINDER VIEWS
# ─────────────────────────────────────────────────────────────────────────────

@login_required
def reminder_create(request, note_pk):
    note = get_object_or_404(Note, pk=note_pk, user=request.user)
    if request.method == 'POST':
        form = ReminderForm(request.POST)
        if form.is_valid():
            services.create_reminder(
                note=note,
                remind_at=form.cleaned_data['remind_at'],
                message=form.cleaned_data.get('message', ''),
                repeat_pattern=form.cleaned_data.get('repeat_pattern', 'none'),
            )
            messages.success(request, '✅ Нагадування додано!')
    return redirect('hello_app:note_detail', pk=note_pk)


@login_required
def reminder_delete(request, pk):
    reminder = get_object_or_404(Reminder, pk=pk, note__user=request.user)
    note_pk = reminder.note_id
    if request.method == 'POST':
        services.delete_reminder(reminder)
        messages.warning(request, '🗑️ Нагадування видалено.')
    return redirect('hello_app:note_detail', pk=note_pk)
```

### С11 — Маршрути: `hello_app/urls.py`

```python title="hello_app/urls.py"
from django.urls import path
from . import views

app_name = "hello_app"

urlpatterns = [
    path('', views.index, name='index'),

    # ── Notes (main CRUD) ──────────────────────────────────────────────────────
    path('notes/', views.note_list, name='note_list'),
    path('notes/new/', views.note_create, name='note_create'),
    path('notes/<int:pk>/', views.note_detail, name='note_detail'),
    path('notes/<int:pk>/edit/', views.note_edit, name='note_edit'),
    path('notes/<int:pk>/delete/', views.note_delete, name='note_delete'),

    # ── Notebooks ──────────────────────────────────────────────────────────────
    path('notebooks/', views.notebook_list, name='notebook_list'),
    path('notebooks/new/', views.notebook_create, name='notebook_create'),
    path('notebooks/<int:pk>/edit/', views.notebook_edit, name='notebook_edit'),
    path('notebooks/<int:pk>/delete/', views.notebook_delete, name='notebook_delete'),

    # ── Tags ───────────────────────────────────────────────────────────────────
    path('tags/new/', views.tag_create, name='tag_create'),

    # ── Registration ───────────────────────────────────────────────────────────
    path('register/', views.register, name='register'),

    # ── TodoList ───────────────────────────────────────────────────────────────
    path('todo/',                             views.todo_list_list,    name='todo_list'),
    path('todo/new/',                         views.todo_list_create,  name='todo_create'),
    path('todo/<int:pk>/',                    views.todo_list_detail,  name='todo_detail'),
    path('todo/<int:pk>/edit/',               views.todo_list_edit,    name='todo_edit'),
    path('todo/<int:pk>/delete/',             views.todo_list_delete,  name='todo_delete'),
    path('todo/<int:pk>/share/',              views.todo_list_share,   name='todo_share'),
    path('todo/<int:list_pk>/items/add/',     views.todo_item_add,     name='todo_item_add'),
    path('todo/items/<int:pk>/toggle/',       views.todo_item_toggle,  name='todo_item_toggle'),
    path('todo/items/<int:pk>/delete/',       views.todo_item_delete,  name='todo_item_delete'),

    # ── ShoppingList ────────────────────────────────────────────────────────────
    path('shopping/',                              views.shopping_list_list,    name='shopping_list'),
    path('shopping/new/',                          views.shopping_list_create,  name='shopping_create'),
    path('shopping/<int:pk>/',                     views.shopping_list_detail,  name='shopping_detail'),
    path('shopping/<int:pk>/edit/',                views.shopping_list_edit,    name='shopping_edit'),
    path('shopping/<int:pk>/delete/',              views.shopping_list_delete,  name='shopping_delete'),
    path('shopping/<int:pk>/share/',               views.shopping_list_share,   name='shopping_share'),
    path('shopping/<int:list_pk>/items/add/',      views.shop_item_add,         name='shop_item_add'),
    path('shopping/items/<int:pk>/toggle/',        views.shop_item_toggle,      name='shop_item_toggle'),
    path('shopping/items/<int:pk>/delete/',        views.shop_item_delete,      name='shop_item_delete'),

    # ── Reminders ──────────────────────────────────────────────────────────────
    path('notes/<int:note_pk>/reminders/add/', views.reminder_create, name='reminder_create'),
    path('reminders/<int:pk>/delete/',         views.reminder_delete,  name='reminder_delete'),
]
```

### С12 — Шаблони рівнів 1 і 2, вхід і компоненти

**Рівень 1 — `templates/base.html`**: HTML-оболонка, Bootstrap 5.3 і Bootstrap Icons з CDN, наші CSS.

```html title="templates/base.html"
<!DOCTYPE html>
<html lang="uk" data-bs-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{% block title %}Notes{% endblock %} — CrispyNotes</title>

  <!-- Bootstrap 5 CDN (educational project — no npm/Vite) -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
        rel="stylesheet"
        integrity="sha384-QWTKZyjpPEjISv5WaRU9OFeRpok6YctnYmDr5pNlyT2bRjXh0JMhjY6hW+ALEwIH"
        crossorigin="anonymous">
  <!-- Bootstrap Icons -->
  <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">

  {% load static %}
  <link rel="stylesheet" href="{% static 'hello_app/css/app.css' %}">

  {% block extra_css %}{% endblock %}
</head>
<body>

  {% block body %}
    {% block content %}{% endblock %}
  {% endblock %}

  <!-- Bootstrap JS -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

  {% block extra_js %}{% endblock %}
</body>
</html>
```

**Рівень 2 — `templates/layouts/dashboard.html`**: каркас кабінету — sidebar (дані з context processor), topbar, Django messages як Bootstrap-алерти, блок `content` для сторінки.

```html title="templates/layouts/dashboard.html"
{% extends 'base.html' %}
{% load static %}

{#
  layouts/dashboard.html — SaaS Dashboard Layout
  ════════════════════════════════════════════════
  Рівень 2 ієрархії шаблонів:
    base.html → layouts/dashboard.html → hello_app/note_list.html

  Цей шаблон надає:
    - Sidebar з навігацією та sidebar_context (notebooks, tags)
    - Topbar з пошуком та аватаром
    - Систему Django Messages → Bootstrap alerts
    - Слоти: [block content], [block topbar_title]
#}

{% block body %}
<div class="d-flex vh-100 overflow-hidden">

  <!-- ════════════════════════════════════════════════════════
       SIDEBAR
       sidebar_context (notebooks, tags) надходить з
       hello_app/context_processors.py → автоматично у всіх вью
  ════════════════════════════════════════════════════════ -->
  <nav id="sidebar" class="sidebar d-flex flex-column p-3" style="width: 260px; min-height: 100vh;">

    <!-- Бренд -->
    <a href="{% url 'hello_app:note_list' %}"
       class="d-flex align-items-center mb-3 text-decoration-none"
       style="color: var(--text-primary);">
      <i class="bi bi-journal-text fs-4 me-2" style="color: var(--accent);"></i>
      <span class="fs-5 fw-semibold">CrispyNotes</span>
    </a>

    <hr>

    <!-- Нотатки -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Нотатки</p>
    <ul class="nav nav-pills flex-column mb-3">
      <li class="nav-item">
        <a href="{% url 'hello_app:notebook_list' %}"
           class="nav-link {% if 'notebook' in request.resolver_match.url_name %}active{% endif %}">
          <i class="bi bi-collection me-2"></i>Записники
        </a>
      </li>
      <li class="nav-item">
        <a href="{% url 'hello_app:note_list' %}"
           class="nav-link {% if request.resolver_match.url_name == 'note_list' %}active{% endif %}">
          <i class="bi bi-journal-text me-2"></i>Всі нотатки
        </a>
      </li>
      <li class="nav-item">
        <a href="{% url 'hello_app:note_create' %}"
           class="nav-link {% if request.resolver_match.url_name == 'note_create' %}active{% endif %}">
          <i class="bi bi-plus-circle me-2"></i>Нова нотатка
        </a>
      </li>
    </ul>

    <!-- Задачі -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Задачі</p>
    <ul class="nav nav-pills flex-column mb-3">
      <li>
        <a href="{% url 'hello_app:todo_list' %}"
           class="nav-link {% if 'todo' in request.resolver_match.url_name %}active{% endif %} d-flex align-items-center justify-content-between">
          <span><i class="bi bi-check2-square me-2"></i>Список справ</span>
          {% if sidebar_todo_count %}
          <span class="badge bg-primary rounded-pill">{{ sidebar_todo_count }}</span>
          {% endif %}
        </a>
      </li>
      <li>
        <a href="{% url 'hello_app:shopping_list' %}"
           class="nav-link {% if 'shopping' in request.resolver_match.url_name %}active{% endif %} d-flex align-items-center justify-content-between">
          <span><i class="bi bi-cart me-2"></i>Покупки</span>
          {% if sidebar_shopping_count %}
          <span class="badge bg-secondary rounded-pill">{{ sidebar_shopping_count }}</span>
          {% endif %}
        </a>
      </li>
    </ul>

    <hr>

    <!-- Записники (з sidebar_context) -->
    {% if sidebar_notebooks %}
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Записники</p>
    <ul class="nav nav-pills flex-column mb-3">
      {% for nb in sidebar_notebooks %}
      <li>
        <a href="{% url 'hello_app:note_list' %}?notebook={{ nb.pk }}"
           class="nav-link py-1 d-flex align-items-center justify-content-between">
          <span>
            <span class="me-1" style="color: {{ nb.color }};">●</span>
            {{ nb.title|truncatechars:18 }}
          </span>
          <span class="badge bg-secondary rounded-pill">{{ nb.note_count }}</span>
        </a>
      </li>
      {% endfor %}
    </ul>
    {% endif %}

    <!-- Теги -->
    <p class="sidebar-label text-uppercase fw-semibold mb-1 px-2">Теги</p>
    {% if sidebar_tags %}
    <div class="px-2 mb-2 d-flex flex-wrap gap-1">
      {% for tag in sidebar_tags %}
      <a href="{% url 'hello_app:note_list' %}?tag={{ tag.pk }}"
         class="badge text-decoration-none"
         style="background-color: {{ tag.color }}; color: white;">
        #{{ tag.name }}
      </a>
      {% endfor %}
    </div>
    {% endif %}
    <ul class="nav nav-pills flex-column mb-3">
      <li>
        <a href="{% url 'hello_app:tag_create' %}" class="nav-link">
          <i class="bi bi-tags me-2"></i>Новий тег
        </a>
      </li>
    </ul>


  </nav>
  <!-- /SIDEBAR -->

  <!-- ════════════════════════════════════════════════════════
       MAIN: Topbar + Content
  ════════════════════════════════════════════════════════ -->
  <div class="d-flex flex-column flex-grow-1 overflow-auto">

    <!-- TOPBAR -->
    <header class="topbar d-flex align-items-center px-4 py-2">
      <h6 class="mb-0 me-auto fw-semibold" style="color: var(--text-primary);">
        {% block topbar_title %}Нотатки{% endblock %}
      </h6>

      <!-- Пошук -->
      <form class="d-flex me-3" method="get" action="{% url 'hello_app:note_list' %}">
        <div class="input-group input-group-sm">
          <input type="search" name="q" value="{{ request.GET.q|default:'' }}"
                 class="form-control" placeholder="Пошук нотаток...">
          <button class="btn btn-outline-secondary" type="submit">
            <i class="bi bi-search"></i>
          </button>
        </div>
      </form>

      <!-- Профіль / Вихід -->
      <div class="dropdown">
        <a href="#" class="d-flex align-items-center text-decoration-none dropdown-toggle"
           style="color: var(--text-primary);"
           data-bs-toggle="dropdown">
          <i class="bi bi-person-circle fs-5 me-1"></i>
          <span class="small fw-semibold">{{ request.user.username }}</span>
        </a>
        <ul class="dropdown-menu dropdown-menu-dark dropdown-menu-end text-small shadow">
          <li><a class="dropdown-item" href="{% url 'hello_app:notebook_list' %}">Мої записники</a></li>
          <li><hr class="dropdown-divider"></li>
          <li>
            <form method="post" action="{% url 'logout' %}">
              {% csrf_token %}
              <button type="submit" class="dropdown-item text-danger">
                <i class="bi bi-box-arrow-right me-1"></i>Вийти
              </button>
            </form>
          </li>
        </ul>
      </div>
    </header>
    <!-- /TOPBAR -->

    <!-- DJANGO MESSAGES → Bootstrap Alerts -->
    {% if messages %}
    <div class="px-4 pt-3">
      {% for message in messages %}
      <div class="alert alert-{{ message.tags }} alert-dismissible fade show" role="alert">
        {{ message }}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
      </div>
      {% endfor %}
    </div>
    {% endif %}

    <!-- PAGE CONTENT -->
    <main class="flex-grow-1 p-4 overflow-auto">
      {% block content %}{% endblock %}
    </main>
    <!-- /PAGE CONTENT -->

  </div>
  <!-- /MAIN -->

</div>
{% endblock %}
```

**Вхід і реєстрація** — розширюють одразу `base.html` (без sidebar: гість ще не увійшов).

```html title="templates/registration/login.html"
{% extends 'base.html' %}
{% load crispy_forms_tags %}

{% block title %}Вхід — CrispyNotes{% endblock %}

{% block body %}
<div class="min-vh-100 d-flex align-items-center justify-content-center">
  <div class="card shadow-sm" style="width: 380px;">
    <div class="card-body p-4">

      <div class="text-center mb-4">
        <i class="bi bi-journal-text display-4 text-primary"></i>
        <h5 class="fw-bold mt-2 mb-0">CrispyNotes</h5>
        <p class="text-muted small">Увійди до свого акаунту</p>
      </div>

      {% if form.errors %}
      <div class="alert alert-danger py-2 small">
        <i class="bi bi-exclamation-circle me-1"></i>
        Невірний логін або пароль.
      </div>
      {% endif %}

      <form method="post">
        {% csrf_token %}
        <div class="mb-3">
          <label for="{{ form.username.id_for_label }}" class="form-label fw-semibold">
            Логін
          </label>
          <input type="text"
                 name="{{ form.username.html_name }}"
                 id="{{ form.username.id_for_label }}"
                 class="form-control {% if form.username.errors %}is-invalid{% endif %}"
                 autofocus>
        </div>
        <div class="mb-4">
          <label for="{{ form.password.id_for_label }}" class="form-label fw-semibold">
            Пароль
          </label>
          <input type="password"
                 name="{{ form.password.html_name }}"
                 id="{{ form.password.id_for_label }}"
                 class="form-control {% if form.password.errors %}is-invalid{% endif %}">
        </div>
        <input type="hidden" name="next" value="{{ next }}">
        <button type="submit" class="btn btn-primary w-100">
          <i class="bi bi-box-arrow-in-right me-1"></i>Увійти
        </button>
      </form>

      <hr class="my-3">
      <p class="text-center text-muted small mb-0">
        Немає акаунту?
        <a href="{% url 'hello_app:register' %}">Зареєструватись</a>
      </p>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="templates/registration/register.html"
{% extends 'base.html' %}
{% load crispy_forms_tags %}

{% block title %}Реєстрація — CrispyNotes{% endblock %}

{% block body %}
<div class="min-vh-100 d-flex align-items-center justify-content-center">
  <div class="card shadow-sm" style="width: 420px;">
    <div class="card-body p-4">

      <div class="text-center mb-4">
        <i class="bi bi-journal-text display-4 text-primary"></i>
        <h5 class="fw-bold mt-2 mb-0">CrispyNotes</h5>
        <p class="text-muted small">Створити акаунт</p>
      </div>

      {% if form.errors %}
      <div class="alert alert-danger py-2 small">
        <i class="bi bi-exclamation-circle me-1"></i>
        Перевір заповнені поля.
      </div>
      {% endif %}

      <form method="post">
        {% csrf_token %}
        {{ form|crispy }}
        <button type="submit" class="btn btn-primary w-100 mt-2">
          <i class="bi bi-person-check me-1"></i>Зареєструватись
        </button>
      </form>

      <hr class="my-3">
      <p class="text-center text-muted small mb-0">
        Вже є акаунт? <a href="{% url 'login' %}">Увійти</a>
      </p>
    </div>
  </div>
</div>
{% endblock %}
```

**Компоненти** — маленькі шаблони для `{% include %}`. У поточних сторінках вони ще не підключені — це заготовки: як підключити, показано в коментарі на початку кожного файлу (і в [Кроці 9](#крок-9--components)).

```html title="templates/components/empty_state.html"
{#
  components/empty_state.html
  Використання:
    {% include 'components/empty_state.html' with
        icon="journal-text"
        title="Нотаток поки немає"
        description="Створи першу нотатку, щоб почати"
        cta_url=note_create_url
        cta_label="Створити нотатку"
    %}
#}
<div class="text-center py-5">
  <i class="bi bi-{{ icon|default:'inbox' }} display-1 text-muted"></i>
  <h5 class="mt-3 text-muted">{{ title|default:"Нічого не знайдено" }}</h5>
  {% if description %}
  <p class="text-muted">{{ description }}</p>
  {% endif %}
  {% if cta_url %}
  <a href="{{ cta_url }}" class="btn btn-primary mt-2">
    <i class="bi bi-plus-lg me-1"></i>{{ cta_label|default:"Додати" }}
  </a>
  {% endif %}
</div>
```

```html title="templates/components/pagination.html"
{#
  components/pagination.html
  Використання:
    {% include 'components/pagination.html' with page_obj=page_obj %}
  Вимагає: page_obj — Django Page object (Paginator.get_page())
#}
{% if page_obj.has_other_pages %}
<nav aria-label="Пагінація" class="mt-4">
  <ul class="pagination justify-content-center">

    {% if page_obj.has_previous %}
    <li class="page-item">
      <a class="page-link" href="?page={{ page_obj.previous_page_number }}{% for key, value in request.GET.items %}{% if key != 'page' %}&{{ key }}={{ value }}{% endif %}{% endfor %}">
        <span aria-hidden="true">&laquo;</span>
      </a>
    </li>
    {% else %}
    <li class="page-item disabled"><span class="page-link">&laquo;</span></li>
    {% endif %}

    {% for num in page_obj.paginator.page_range %}
      {% if page_obj.number == num %}
      <li class="page-item active"><span class="page-link">{{ num }}</span></li>
      {% elif num > page_obj.number|add:'-3' and num < page_obj.number|add:'3' %}
      <li class="page-item">
        <a class="page-link" href="?page={{ num }}{% for key, value in request.GET.items %}{% if key != 'page' %}&{{ key }}={{ value }}{% endif %}{% endfor %}">{{ num }}</a>
      </li>
      {% endif %}
    {% endfor %}

    {% if page_obj.has_next %}
    <li class="page-item">
      <a class="page-link" href="?page={{ page_obj.next_page_number }}{% for key, value in request.GET.items %}{% if key != 'page' %}&{{ key }}={{ value }}{% endif %}{% endfor %}">
        <span aria-hidden="true">&raquo;</span>
      </a>
    </li>
    {% else %}
    <li class="page-item disabled"><span class="page-link">&raquo;</span></li>
    {% endif %}

  </ul>
</nav>
{% endif %}
```

```html title="templates/components/confirm_modal.html"
{#
  components/confirm_modal.html — Модальне вікно підтвердження видалення
  Використання:
    {% include 'components/confirm_modal.html' with
        modal_id="deleteNote"
        title="Видалити нотатку?"
        body="Цю дію неможливо скасувати."
        form_action=delete_url
    %}
  Тригер: <button data-bs-toggle="modal" data-bs-target="#{{ modal_id }}Modal">Видалити</button>
#}
<div class="modal fade" id="{{ modal_id }}Modal" tabindex="-1" aria-labelledby="{{ modal_id }}Label" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered">
    <div class="modal-content">
      <div class="modal-header border-0">
        <h5 class="modal-title text-danger" id="{{ modal_id }}Label">
          <i class="bi bi-exclamation-triangle me-2"></i>{{ title|default:"Підтвердження" }}
        </h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
      </div>
      <div class="modal-body">
        <p class="text-muted mb-0">{{ body|default:"Ви впевнені, що хочете видалити цей елемент?" }}</p>
      </div>
      <div class="modal-footer border-0">
        <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">Скасувати</button>
        <form method="post" action="{{ form_action }}" class="d-inline">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">
            <i class="bi bi-trash me-1"></i>Видалити
          </button>
        </form>
      </div>
    </div>
  </div>
</div>
```

### С13 — Сторінки застосунку (рівень 3)

Усі сторінки, крім `index.html`, починаються з `{% extends 'layouts/dashboard.html' %}` і заповнюють лише `{% block content %}`.

**Головна** — вітрина для гостя:

```html title="hello_app/templates/hello_app/index.html"
{% extends 'base.html' %}
{% load static %}

{% block title %}CrispyNotes — Навчальний Проєкт{% endblock %}

{% block body %}
<div class="min-vh-100 d-flex flex-column justify-content-center align-items-center bg-light">
  <div class="text-center px-4" style="max-width: 600px;">
    <i class="bi bi-journal-text display-1 text-primary mb-3"></i>
    <h1 class="display-5 fw-bold mb-3">CrispyNotes</h1>
    <p class="lead text-muted mb-4">
      Навчальний Django-проєкт, що демонструє
      <strong>django-crispy-forms</strong> + Bootstrap5 +
      SaaS Dashboard Template Architecture.
    </p>

    <div class="d-flex gap-3 justify-content-center flex-wrap mb-5">
      <a href="{% url 'login' %}" class="btn btn-primary btn-lg px-5">
        <i class="bi bi-box-arrow-in-right me-2"></i>Увійти
      </a>
    </div>

    <div class="row g-3 text-start">
      <div class="col-md-4">
        <div class="card h-100 border-0 shadow-sm">
          <div class="card-body">
            <i class="bi bi-1-circle text-primary fs-4 mb-2 d-block"></i>
            <h6 class="fw-semibold">Raw Django</h6>
            <p class="small text-muted mb-0">
              <code>{{ form.as_p }}</code> — без стилів, тільки HTML
            </p>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card h-100 border-0 shadow-sm">
          <div class="card-body">
            <i class="bi bi-2-circle text-secondary fs-4 mb-2 d-block"></i>
            <h6 class="fw-semibold">Manual Bootstrap</h6>
            <p class="small text-muted mb-0">
              Ручне написання Bootstrap HTML для кожного поля — 60+ рядків
            </p>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card h-100 border-0 bg-primary text-white shadow-sm">
          <div class="card-body">
            <i class="bi bi-3-circle fs-4 mb-2 d-block"></i>
            <h6 class="fw-semibold">Crispy Forms</h6>
            <p class="small mb-0">
              <code>{% verbatim %}{% crispy form %}{% endverbatim %}</code> — один тег,
              Python Layout, нуль HTML у шаблоні
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

**Нотатки** — список з пошуком (`?q=`) і фільтрами за записником і тегом, перегляд із формою нагадування, форма, підтвердження видалення:

```html title="hello_app/templates/hello_app/note_list.html"
{% extends 'layouts/dashboard.html' %}
{% load static %}

{% block topbar_title %}
  {% if active_notebook %}{{ active_notebook.title }}
  {% elif active_tag %}#{{ active_tag.name }}
  {% elif search %}Пошук: "{{ search }}"
  {% else %}Всі нотатки{% endif %}
{% endblock %}

{% block content %}

{# §1 §7 Заголовок сторінки + KPI-лічильник #}
<div class="d-flex justify-content-between align-items-center mb-3">
  <div class="d-flex align-items-center gap-2">
    <h5 class="page-title mb-0">
      <i class="bi bi-journal-text me-2 text-primary"></i>
      {% if active_notebook %}{{ active_notebook.title }}
      {% elif active_tag %}#{{ active_tag.name }}
      {% elif search %}Пошук: "{{ search }}"
      {% else %}Нотатки{% endif %}
    </h5>
    {# §7 KPI: кількість нотаток — видно тільки якщо є результати #}
    {% if notes %}
    <span class="badge rounded-pill bg-primary bg-opacity-10 text-primary"
          style="font-size:0.72rem;">{{ notes|length }}</span>
    {% endif %}
  </div>
  <a href="{% url 'hello_app:note_create' %}" class="btn btn-primary btn-sm">
    <i class="bi bi-plus-lg me-1"></i>Нова нотатка
  </a>
</div>

{# Активні фільтри #}
{% if active_tag or active_notebook or search %}
<div class="d-flex align-items-center mb-3 gap-2 flex-wrap">
  <span class="text-muted small">Фільтри:</span>
  {% if active_notebook %}
  <span class="badge bg-primary">
    <i class="bi bi-collection me-1"></i>{{ active_notebook.title }}
    <a href="{% url 'hello_app:note_list' %}" class="text-white ms-1">×</a>
  </span>
  {% endif %}
  {% if active_tag %}
  <span class="badge" style="background-color: {{ active_tag.color }};">
    #{{ active_tag.name }}
    <a href="{% url 'hello_app:note_list' %}" class="text-white ms-1">×</a>
  </span>
  {% endif %}
  {% if search %}
  <span class="badge bg-secondary">
    <i class="bi bi-search me-1"></i>"{{ search }}"
    <a href="{% url 'hello_app:note_list' %}" class="text-white ms-1">×</a>
  </span>
  {% endif %}
</div>
{% endif %}

{# Список нотаток #}
{% if notes %}
<div class="row g-3">
  {% for note in notes %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 note-card {% if note.is_pinned %}border-warning{% endif %} shadow-sm">
      {% if note.is_pinned %}
      <div class="card-header py-1 bg-warning bg-opacity-10 border-warning">
        <small class="text-warning"><i class="bi bi-pin-fill me-1"></i>Закріплено</small>
      </div>
      {% endif %}
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <a href="{% url 'hello_app:note_detail' note.pk %}" class="text-decoration-none">
            <h6 class="card-title mb-0">{{ note.title }}</h6>
          </a>
          {% if note.priority >= 4 %}
          <span class="badge bg-danger ms-1">{{ note.get_priority_display }}</span>
          {% elif note.priority == 3 %}
          <span class="badge bg-warning text-dark ms-1">{{ note.get_priority_display }}</span>
          {% elif note.priority == 2 %}
          <span class="badge bg-info ms-1">{{ note.get_priority_display }}</span>
          {% endif %}
        </div>

        {% if note.content %}
        <p class="card-text small">{{ note.content|truncatechars:120 }}</p>
        {% endif %}

        {% if note.tags.all %}
        <div class="d-flex flex-wrap gap-1 mb-1">
          {% for tag in note.tags.all %}
          <a href="{% url 'hello_app:note_list' %}?tag={{ tag.pk }}"
             class="badge text-decoration-none"
             style="background-color: {{ tag.color }}; color: white;">#{{ tag.name }}</a>
          {% endfor %}
        </div>
        {% endif %}
      </div>

      <div class="card-footer bg-transparent d-flex justify-content-between align-items-center py-2">
        <small class="text-muted">
          {% if note.notebook %}
          <i class="bi bi-collection me-1" style="color: {{ note.notebook.color }};"></i>
          {{ note.notebook.title|truncatechars:15 }}
          {% else %}
          <i class="bi bi-journal me-1"></i>Без записника
          {% endif %}
          <span class="opacity-50 mx-1">·</span>
          {{ note.updated_at|date:"d.m.Y" }}
        </small>
        <div class="btn-group btn-group-sm">
          <a href="{% url 'hello_app:note_edit' note.pk %}" class="btn btn-outline-secondary btn-sm py-0"
             title="Редагувати"><i class="bi bi-pencil"></i></a>
          <a href="{% url 'hello_app:note_delete' note.pk %}" class="btn btn-outline-danger btn-sm py-0"
             title="Видалити"><i class="bi bi-trash"></i></a>
        </div>
      </div>
    </div>
  </div>
  {% endfor %}
</div>

{% else %}
{# §7 Empty State: контекстна іконка + чіткий CTA #}
<div class="text-center py-5 my-2">
  <div class="display-1 text-muted opacity-25">
    {% if search %}<i class="bi bi-search"></i>
    {% else %}<i class="bi bi-journal-plus"></i>
    {% endif %}
  </div>
  <p class="mt-3 mb-1 fw-semibold text-muted">
    {% if search %}За запитом «{{ search }}» нічого не знайдено
    {% elif active_tag %}Немає нотаток з тегом #{{ active_tag.name }}
    {% elif active_notebook %}Записник «{{ active_notebook.title }}» порожній
    {% else %}Ще немає жодної нотатки
    {% endif %}
  </p>
  {# §1 Один .btn-primary як заклик до дії у пустому стані #}
  {% if search %}
  <a href="{% url 'hello_app:note_list' %}" class="btn btn-outline-secondary btn-sm mt-2">
    <i class="bi bi-x me-1"></i>Очистити пошук
  </a>
  {% else %}
  <a href="{% url 'hello_app:note_create' %}" class="btn btn-primary mt-2">
    <i class="bi bi-plus-circle me-1"></i>Створити першу нотатку
  </a>
  {% endif %}
</div>
{% endif %}

{% endblock %}
```

```html title="hello_app/templates/hello_app/note_detail.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ note.title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-8">
    <div class="card shadow-sm">
      <div class="card-header d-flex justify-content-between align-items-center">
        <div>
          {% if note.priority >= 4 %}
          <span class="badge bg-danger me-2">{{ note.get_priority_display }}</span>
          {% elif note.priority == 3 %}
          <span class="badge bg-warning text-dark me-2">{{ note.get_priority_display }}</span>
          {% endif %}
          {% if note.is_pinned %}
          <span class="badge bg-warning text-dark"><i class="bi bi-pin-fill me-1"></i>Закріплено</span>
          {% endif %}
        </div>
        <div class="btn-group btn-group-sm">
          <a href="{% url 'hello_app:note_edit' note.pk %}" class="btn btn-outline-primary">
            <i class="bi bi-pencil me-1"></i>Редагувати
          </a>
          <a href="{% url 'hello_app:note_delete' note.pk %}" class="btn btn-outline-danger">
            <i class="bi bi-trash me-1"></i>Видалити
          </a>
        </div>
      </div>

      <div class="card-body">
        <h4>{{ note.title }}</h4>

        {% if note.content %}
        <p class="text-muted" style="white-space: pre-wrap;">{{ note.content }}</p>
        {% else %}
        <p class="text-muted fst-italic">Нотатка без змісту</p>
        {% endif %}
      </div>

      <div class="card-footer text-muted small d-flex flex-wrap gap-3">
        <span><i class="bi bi-calendar me-1"></i>Створено: {{ note.created_at|date:"d.m.Y H:i" }}</span>
        <span><i class="bi bi-clock me-1"></i>Оновлено: {{ note.updated_at|date:"d.m.Y H:i" }}</span>
        {% if note.notebook %}
        <span>
          <i class="bi bi-collection me-1" style="color: {{ note.notebook.color }};"></i>
          {{ note.notebook.title }}
        </span>
        {% endif %}
      </div>
    </div>

    <!-- Теги -->
    {% if note.tags.all %}
    <div class="mt-3 d-flex flex-wrap gap-2 align-items-center">
      <span class="text-muted small">Теги:</span>
      {% for tag in note.tags.all %}
      <a href="{% url 'hello_app:note_list' %}?tag={{ tag.pk }}"
         class="badge text-decoration-none"
         style="background-color: {{ tag.color }}; color: white; font-size: 0.85rem;">
        #{{ tag.name }}
      </a>
      {% endfor %}
    </div>
    {% endif %}

    <!-- Нагадування -->
    <div class="card mt-3 border-info">
      <div class="card-header bg-info bg-opacity-10 text-info py-2">
        <i class="bi bi-bell me-2"></i>Нагадування
      </div>

      {% if note.upcoming_reminders %}
      <ul class="list-group list-group-flush">
        {% for reminder in note.upcoming_reminders %}
        <li class="list-group-item d-flex justify-content-between align-items-center">
          <span>
            <i class="bi bi-clock me-2 text-info"></i>
            {{ reminder.remind_at|date:"d.m.Y H:i" }}
            {% if reminder.message %} — {{ reminder.message }}{% endif %}
            {% if reminder.repeat_pattern != 'none' %}
            <span class="badge bg-secondary ms-1">{{ reminder.get_repeat_pattern_display }}</span>
            {% endif %}
          </span>
          <form method="post" action="{% url 'hello_app:reminder_delete' reminder.pk %}" class="ms-2">
            {% csrf_token %}
            <button type="submit" class="btn btn-sm btn-outline-danger py-0 px-1"
                    onclick="return confirm('Видалити нагадування?')">
              <i class="bi bi-trash"></i>
            </button>
          </form>
        </li>
        {% endfor %}
      </ul>
      {% else %}
      <div class="card-body text-muted small py-2">
        <i class="bi bi-bell-slash me-1"></i>Немає нагадувань
      </div>
      {% endif %}

      <div class="card-footer bg-transparent">
        {% crispy reminder_form %}
      </div>
    </div>

  </div>

  <div class="col-lg-4">
    <a href="{% url 'hello_app:note_list' %}" class="btn btn-outline-secondary w-100 mb-3">
      <i class="bi bi-arrow-left me-1"></i>Всі нотатки
    </a>
    <a href="{% url 'hello_app:note_create' %}" class="btn btn-primary w-100">
      <i class="bi bi-plus-lg me-1"></i>Нова нотатка
    </a>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/note_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{#
  note_form.html — TIER 3: Crispy Forms
  ════════════════════════════════════════════════════════
  Детальне порівняння TIER 1/2/3 — у README.md §03 «Еволюція форм».

  TIER 1 ({{ form.as_p }}): <p><label><input></p> — без Bootstrap-класів.
  TIER 2 (~80 рядків): кожне поле вручну з form-control, is-invalid тощо.
  TIER 3 (цей файл): Layout у forms.py → {% crispy form %} — один тег.
#}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row justify-content-center">
  <div class="col-xl-6 col-lg-8">
    <div class="card shadow-sm">
      <div class="card-header bg-primary text-white">
        <h6 class="mb-0"><i class="bi bi-journal-plus me-2"></i>{{ title }}</h6>
      </div>
      <div class="card-body p-4">
        {% crispy form %}
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/note_confirm_delete.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Видалення нотатки{% endblock %}

{% block content %}
<div class="row">
  <div class="col-md-6 offset-md-3">
    <div class="card shadow-sm border-danger">
      <div class="card-header bg-danger text-white">
        <h6 class="mb-0"><i class="bi bi-exclamation-triangle me-2"></i>Підтвердити видалення</h6>
      </div>
      <div class="card-body">
        <p>Ти збираєшся видалити нотатку:</p>
        <blockquote class="blockquote bg-secondary bg-opacity-25 p-3 rounded">
          <p class="mb-0 fw-semibold">{{ note.title }}</p>
          {% if note.content %}
          <footer class="blockquote-footer mt-1">{{ note.content|truncatechars:100 }}</footer>
          {% endif %}
        </blockquote>
        <p class="text-danger small mt-3 mb-0">
          <i class="bi bi-exclamation-circle me-1"></i>
          Цю дію неможливо скасувати.
        </p>
      </div>
      <div class="card-footer d-flex gap-2">
        <form method="post">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">
            <i class="bi bi-trash me-1"></i>Видалити
          </button>
        </form>
        <a href="{% url 'hello_app:note_detail' note.pk %}" class="btn btn-outline-secondary">
          Скасувати
        </a>
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

**Записники й теги:**

```html title="hello_app/templates/hello_app/notebook_list.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Записники{% endblock %}

{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
  <h5 class="mb-0">Мої записники</h5>
  <a href="{% url 'hello_app:notebook_create' %}" class="btn btn-primary btn-sm">
    <i class="bi bi-plus-lg me-1"></i>Новий записник
  </a>
</div>

{% if notebooks %}
<div class="row g-3">
  {% for nb in notebooks %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 shadow-sm" style="border-left: 4px solid {{ nb.color }};">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-center mb-2">
          <h6 class="card-title mb-0">
            <span style="color: {{ nb.color }};">●</span>
            {{ nb.title }}
            {% if nb.is_default %}
            <span class="badge bg-success ms-1 small">За замовчуванням</span>
            {% endif %}
          </h6>
          <span class="badge bg-secondary">{{ nb.note_count }} нотаток</span>
        </div>
        {% if nb.description %}
        <p class="card-text text-muted small">{{ nb.description|truncatechars:80 }}</p>
        {% endif %}
      </div>
      <div class="card-footer bg-transparent d-flex justify-content-between align-items-center">
        <a href="{% url 'hello_app:note_list' %}?notebook={{ nb.pk }}"
           class="btn btn-sm btn-outline-primary">
          <i class="bi bi-journal-text me-1"></i>Нотатки
        </a>
        <div class="btn-group btn-group-sm">
          <a href="{% url 'hello_app:notebook_edit' nb.pk %}" class="btn btn-outline-secondary">
            <i class="bi bi-pencil"></i>
          </a>
          <a href="{% url 'hello_app:notebook_delete' nb.pk %}" class="btn btn-outline-danger">
            <i class="bi bi-trash"></i>
          </a>
        </div>
      </div>
    </div>
  </div>
  {% endfor %}
</div>
{% else %}
<div class="text-center py-5">
  <i class="bi bi-collection display-1 text-muted"></i>
  <h5 class="mt-3 text-muted">Записників поки немає</h5>
  <p class="text-muted">Записники допомагають організувати нотатки по темах</p>
  <a href="{% url 'hello_app:notebook_create' %}" class="btn btn-primary">
    <i class="bi bi-plus-lg me-1"></i>Новий записник
  </a>
</div>
{% endif %}

{% endblock %}
```

```html title="hello_app/templates/hello_app/notebook_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-6">
    <div class="card shadow-sm">
      <div class="card-header">
        <h6 class="mb-0"><i class="bi bi-collection me-2"></i>{{ title }}</h6>
      </div>
      <div class="card-body">
        {% crispy form %}
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/notebook_confirm_delete.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Видалення записника{% endblock %}

{% block content %}
<div class="row">
  <div class="col-md-6 offset-md-3">
    <div class="card shadow-sm border-danger">
      <div class="card-header bg-danger text-white">
        <h6 class="mb-0"><i class="bi bi-exclamation-triangle me-2"></i>Видалити записник</h6>
      </div>
      <div class="card-body">
        <p>Ти збираєшся видалити записник <strong>«{{ notebook.title }}»</strong>.</p>
        {% if note_count %}
        <div class="alert alert-warning">
          <i class="bi bi-info-circle me-2"></i>
          <strong>{{ note_count }} нотаток</strong> у цьому записнику стануть «без записника».
          Нотатки не будуть видалені.
        </div>
        {% endif %}
      </div>
      <div class="card-footer d-flex gap-2">
        <form method="post">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">
            <i class="bi bi-trash me-1"></i>Видалити
          </button>
        </form>
        <a href="{% url 'hello_app:notebook_list' %}" class="btn btn-outline-secondary">Скасувати</a>
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/tag_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-5">
    <div class="card shadow-sm">
      <div class="card-header">
        <h6 class="mb-0"><i class="bi bi-tags me-2"></i>{{ title }}</h6>
      </div>
      <div class="card-body">
        {% crispy form %}
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

**Списки справ** — на сторінці деталей форма нового пункту вбудована через `{% crispy item_form %}` (`form_tag = False`):

```html title="hello_app/templates/hello_app/todo_list.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Список справ{% endblock %}

{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
  <h5 class="fw-semibold mb-0">Мої списки справ</h5>
  <a href="{% url 'hello_app:todo_create' %}" class="btn btn-primary btn-sm">
    <i class="bi bi-plus-lg me-1"></i>Новий список
  </a>
</div>

{% if todo_lists %}
<div class="row g-3 mb-4">
  {% for todo in todo_lists %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 shadow-sm {% if todo.is_completed %}opacity-75{% endif %}">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <h6 class="card-title mb-0">
            {% if todo.is_completed %}<s class="text-muted">{% endif %}
            {{ todo.title }}
            {% if todo.is_completed %}</s>{% endif %}
          </h6>
          {% if todo.is_completed %}
          <span class="badge bg-success ms-2">Виконано</span>
          {% endif %}
        </div>
        {% if todo.description %}
        <p class="card-text text-muted small">{{ todo.description|truncatechars:80 }}</p>
        {% endif %}
        <div class="d-flex align-items-center gap-2 mt-2">
          <span class="badge bg-primary">{{ todo.done_items }}/{{ todo.total_items }} виконано</span>
          {% if todo.total_items > 0 %}
          <div class="progress flex-grow-1" style="height: 6px;">
            <div class="progress-bar"
                 style="width: {% widthratio todo.done_items todo.total_items 100 %}%;"></div>
          </div>
          {% endif %}
        </div>
      </div>
      <div class="card-footer d-flex gap-2 bg-transparent">
        <a href="{% url 'hello_app:todo_detail' todo.pk %}" class="btn btn-sm btn-outline-primary flex-grow-1">
          <i class="bi bi-list-check me-1"></i>Відкрити
        </a>
        <a href="{% url 'hello_app:todo_edit' todo.pk %}" class="btn btn-sm btn-outline-secondary">
          <i class="bi bi-pencil"></i>
        </a>
        <a href="{% url 'hello_app:todo_delete' todo.pk %}" class="btn btn-sm btn-outline-danger">
          <i class="bi bi-trash"></i>
        </a>
      </div>
    </div>
  </div>
  {% endfor %}
</div>
{% else %}
<div class="text-center text-muted py-5">
  <i class="bi bi-check2-square display-4 opacity-50"></i>
  <p class="mt-2">Немає списків справ.</p>
  <a href="{% url 'hello_app:todo_create' %}" class="btn btn-primary">
    <i class="bi bi-plus-lg me-1"></i>Створити перший
  </a>
</div>
{% endif %}

{% if shared_lists %}
<h6 class="fw-semibold text-muted mb-3 mt-2">
  <i class="bi bi-people me-2"></i>Поділились зі мною
</h6>
<div class="row g-3">
  {% for todo in shared_lists %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 shadow-sm border-info">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <h6 class="card-title mb-0">{{ todo.title }}</h6>
          <span class="badge bg-info text-dark ms-2">від {{ todo.user.username }}</span>
        </div>
        <div class="d-flex align-items-center gap-2 mt-2">
          <span class="badge bg-secondary">{{ todo.done_items }}/{{ todo.total_items }}</span>
          {% if todo.total_items > 0 %}
          <div class="progress flex-grow-1" style="height: 6px;">
            <div class="progress-bar bg-info"
                 style="width: {% widthratio todo.done_items todo.total_items 100 %}%;"></div>
          </div>
          {% endif %}
        </div>
      </div>
      <div class="card-footer bg-transparent">
        <a href="{% url 'hello_app:todo_detail' todo.pk %}" class="btn btn-sm btn-outline-info w-100">
          <i class="bi bi-list-check me-1"></i>Відкрити
        </a>
      </div>
    </div>
  </div>
  {% endfor %}
</div>
{% endif %}
{% endblock %}
```

```html title="hello_app/templates/hello_app/todo_detail.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ todo.title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-8">

    <div class="card shadow-sm mb-3">
      <div class="card-header d-flex justify-content-between align-items-center">
        <div>
          <h5 class="mb-0 fw-semibold">{{ todo.title }}</h5>
          {% if todo.description %}
          <small class="text-muted">{{ todo.description }}</small>
          {% endif %}
        </div>
        {% if is_owner %}
        <div class="btn-group btn-group-sm">
          <a href="{% url 'hello_app:todo_share' todo.pk %}" class="btn btn-outline-info">
            <i class="bi bi-share me-1"></i>Поділитись
          </a>
          <a href="{% url 'hello_app:todo_edit' todo.pk %}" class="btn btn-outline-primary">
            <i class="bi bi-pencil"></i>
          </a>
          <a href="{% url 'hello_app:todo_delete' todo.pk %}" class="btn btn-outline-danger">
            <i class="bi bi-trash"></i>
          </a>
        </div>
        {% endif %}
      </div>

      <!-- Inline add item form -->
      <div class="card-body border-bottom pb-3">
        <form method="post" action="{% url 'hello_app:todo_item_add' todo.pk %}">
          {% csrf_token %}
          {% crispy item_form %}
        </form>
      </div>

      <!-- Items list -->
      {% if todo.items.all %}
      <ul class="list-group list-group-flush">
        {% for item in todo.items.all %}
        <li class="list-group-item d-flex align-items-center gap-2
                   {% if item.is_done %}text-muted{% endif %}">
          <form method="post" action="{% url 'hello_app:todo_item_toggle' item.pk %}" class="mb-0">
            {% csrf_token %}
            <button type="submit" class="btn btn-sm p-0 border-0 bg-transparent"
                    style="font-size: 1.2rem; line-height: 1;">
              {% if item.is_done %}
              <i class="bi bi-check-square-fill text-success"></i>
              {% else %}
              <i class="bi bi-square text-secondary"></i>
              {% endif %}
            </button>
          </form>
          <span class="flex-grow-1 {% if item.is_done %}text-decoration-line-through{% endif %}">
            {{ item.text }}
          </span>
          {% if item.due_date %}
          <small class="text-muted me-2">
            <i class="bi bi-calendar me-1"></i>{{ item.due_date|date:"d.m" }}
          </small>
          {% endif %}
          {% if is_owner %}
          <form method="post" action="{% url 'hello_app:todo_item_delete' item.pk %}" class="mb-0">
            {% csrf_token %}
            <button type="submit" class="btn btn-sm btn-outline-danger py-0 px-1">
              <i class="bi bi-x"></i>
            </button>
          </form>
          {% endif %}
        </li>
        {% endfor %}
      </ul>
      {% else %}
      <div class="card-body text-muted small">
        <i class="bi bi-inbox me-1"></i>Список порожній — додай перше завдання
      </div>
      {% endif %}

    </div>

    <!-- Shared with -->
    {% if todo.shared_with.all %}
    <div class="card shadow-sm border-info">
      <div class="card-body py-2">
        <small class="text-info">
          <i class="bi bi-people me-1"></i>
          Поділено з:
          {% for u in todo.shared_with.all %}
          <span class="badge bg-info text-dark me-1">{{ u.username }}</span>
          {% endfor %}
        </small>
      </div>
    </div>
    {% endif %}

  </div>

  <div class="col-lg-4">
    <a href="{% url 'hello_app:todo_list' %}" class="btn btn-outline-secondary w-100 mb-2">
      <i class="bi bi-arrow-left me-1"></i>Всі списки
    </a>
    <a href="{% url 'hello_app:todo_create' %}" class="btn btn-primary w-100">
      <i class="bi bi-plus-lg me-1"></i>Новий список
    </a>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/todo_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-xl-6 col-lg-8">
    <div class="card shadow-sm">
      <div class="card-header">
        <h5 class="mb-0">{{ title }}</h5>
      </div>
      <div class="card-body">
        {% crispy form %}
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/todo_confirm_delete.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Видалити список{% endblock %}

{% block content %}
<div class="row">
  <div class="col-md-6">
    <div class="card shadow-sm border-danger">
      <div class="card-header bg-danger bg-opacity-10 text-danger">
        <h5 class="mb-0"><i class="bi bi-exclamation-triangle me-2"></i>Видалення списку</h5>
      </div>
      <div class="card-body">
        <p>Видалити список <strong>«{{ todo.title }}»</strong> разом із усіма завданнями?</p>
        <p class="text-muted small">Цю дію неможливо скасувати.</p>
        <form method="post" class="d-flex gap-2 mt-3">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">
            <i class="bi bi-trash me-1"></i>Так, видалити
          </button>
          <a href="{% url 'hello_app:todo_detail' todo.pk %}" class="btn btn-outline-secondary">
            Скасувати
          </a>
        </form>
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

**Списки покупок:**

```html title="hello_app/templates/hello_app/shopping_list.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Покупки{% endblock %}

{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
  <h5 class="fw-semibold mb-0">Мої списки покупок</h5>
  <a href="{% url 'hello_app:shopping_create' %}" class="btn btn-primary btn-sm">
    <i class="bi bi-plus-lg me-1"></i>Новий список
  </a>
</div>

{% if shopping_lists %}
<div class="row g-3 mb-4">
  {% for sl in shopping_lists %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 shadow-sm">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start mb-1">
          <h6 class="card-title mb-0">{{ sl.title }}</h6>
          {% if sl.store_name %}
          <span class="badge bg-secondary ms-2">{{ sl.store_name }}</span>
          {% endif %}
        </div>
        <div class="mt-2">
          <span class="badge bg-warning text-dark">{{ sl.pending_items }} ще купити</span>
          <span class="text-muted small ms-2">з {{ sl.total_items }}</span>
        </div>
      </div>
      <div class="card-footer d-flex gap-2 bg-transparent">
        <a href="{% url 'hello_app:shopping_detail' sl.pk %}" class="btn btn-sm btn-outline-primary flex-grow-1">
          <i class="bi bi-cart me-1"></i>Відкрити
        </a>
        <a href="{% url 'hello_app:shopping_edit' sl.pk %}" class="btn btn-sm btn-outline-secondary">
          <i class="bi bi-pencil"></i>
        </a>
        <a href="{% url 'hello_app:shopping_delete' sl.pk %}" class="btn btn-sm btn-outline-danger">
          <i class="bi bi-trash"></i>
        </a>
      </div>
    </div>
  </div>
  {% endfor %}
</div>
{% else %}
<div class="text-center text-muted py-5">
  <i class="bi bi-cart display-4 opacity-50"></i>
  <p class="mt-2">Немає списків покупок.</p>
  <a href="{% url 'hello_app:shopping_create' %}" class="btn btn-primary">
    <i class="bi bi-plus-lg me-1"></i>Створити перший
  </a>
</div>
{% endif %}

{% if shared_lists %}
<h6 class="fw-semibold text-muted mb-3 mt-2">
  <i class="bi bi-people me-2"></i>Поділились зі мною
</h6>
<div class="row g-3">
  {% for sl in shared_lists %}
  <div class="col-md-6 col-xl-4">
    <div class="card h-100 shadow-sm border-info">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-start mb-1">
          <h6 class="card-title mb-0">{{ sl.title }}</h6>
          <span class="badge bg-info text-dark ms-2">від {{ sl.user.username }}</span>
        </div>
        {% if sl.store_name %}
        <small class="text-muted">{{ sl.store_name }}</small>
        {% endif %}
        <div class="mt-2">
          <span class="badge bg-warning text-dark">{{ sl.pending_items }} ще купити</span>
        </div>
      </div>
      <div class="card-footer bg-transparent">
        <a href="{% url 'hello_app:shopping_detail' sl.pk %}" class="btn btn-sm btn-outline-info w-100">
          <i class="bi bi-cart me-1"></i>Відкрити
        </a>
      </div>
    </div>
  </div>
  {% endfor %}
</div>
{% endif %}
{% endblock %}
```

```html title="hello_app/templates/hello_app/shopping_detail.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ sl.title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-9">

    <div class="card shadow-sm mb-3">
      <div class="card-header d-flex justify-content-between align-items-center">
        <div>
          <h5 class="mb-0 fw-semibold">
            {{ sl.title }}
            {% if sl.store_name %}
            <span class="badge bg-secondary ms-2 fw-normal fs-6">{{ sl.store_name }}</span>
            {% endif %}
          </h5>
          {% if total_price %}
          <small class="text-muted">
            <i class="bi bi-currency-dollar me-1"></i>Орієнтовна сума: <strong>{{ total_price|floatformat:2 }} ₴</strong>
          </small>
          {% endif %}
        </div>
        {% if is_owner %}
        <div class="btn-group btn-group-sm">
          <a href="{% url 'hello_app:shopping_share' sl.pk %}" class="btn btn-outline-info">
            <i class="bi bi-share me-1"></i>Поділитись
          </a>
          <a href="{% url 'hello_app:shopping_edit' sl.pk %}" class="btn btn-outline-primary">
            <i class="bi bi-pencil"></i>
          </a>
          <a href="{% url 'hello_app:shopping_delete' sl.pk %}" class="btn btn-outline-danger">
            <i class="bi bi-trash"></i>
          </a>
        </div>
        {% endif %}
      </div>

      <!-- Inline add item form -->
      <div class="card-body border-bottom pb-3">
        <form method="post" action="{% url 'hello_app:shop_item_add' sl.pk %}">
          {% csrf_token %}
          {% crispy item_form %}
        </form>
      </div>

      <!-- Items list -->
      {% if sl.items.all %}
      <ul class="list-group list-group-flush">
        {% for item in sl.items.all %}
        <li class="list-group-item d-flex align-items-center gap-2
                   {% if item.is_purchased %}text-muted{% endif %}">
          <form method="post" action="{% url 'hello_app:shop_item_toggle' item.pk %}" class="mb-0">
            {% csrf_token %}
            <button type="submit" class="btn btn-sm p-0 border-0 bg-transparent"
                    style="font-size: 1.2rem; line-height: 1;">
              {% if item.is_purchased %}
              <i class="bi bi-check-circle-fill text-success"></i>
              {% else %}
              <i class="bi bi-circle text-secondary"></i>
              {% endif %}
            </button>
          </form>
          <span class="flex-grow-1 {% if item.is_purchased %}text-decoration-line-through{% endif %}">
            {{ item.name }}
          </span>
          <small class="text-muted me-1">
            {{ item.quantity }} {{ item.unit }}
          </small>
          {% if item.estimated_price %}
          <small class="text-muted me-2">{{ item.estimated_price }} ₴</small>
          {% endif %}
          {% if is_owner %}
          <form method="post" action="{% url 'hello_app:shop_item_delete' item.pk %}" class="mb-0">
            {% csrf_token %}
            <button type="submit" class="btn btn-sm btn-outline-danger py-0 px-1">
              <i class="bi bi-x"></i>
            </button>
          </form>
          {% endif %}
        </li>
        {% endfor %}
      </ul>
      {% else %}
      <div class="card-body text-muted small">
        <i class="bi bi-inbox me-1"></i>Список порожній — додай перший товар
      </div>
      {% endif %}
    </div>

    {% if sl.shared_with.all %}
    <div class="card shadow-sm border-info">
      <div class="card-body py-2">
        <small class="text-info">
          <i class="bi bi-people me-1"></i>
          Поділено з:
          {% for u in sl.shared_with.all %}
          <span class="badge bg-info text-dark me-1">{{ u.username }}</span>
          {% endfor %}
        </small>
      </div>
    </div>
    {% endif %}

  </div>

  <div class="col-lg-3">
    <a href="{% url 'hello_app:shopping_list' %}" class="btn btn-outline-secondary w-100 mb-2">
      <i class="bi bi-arrow-left me-1"></i>Всі списки
    </a>
    <a href="{% url 'hello_app:shopping_create' %}" class="btn btn-primary w-100">
      <i class="bi bi-plus-lg me-1"></i>Новий список
    </a>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/shopping_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}{{ title }}{% endblock %}

{% block content %}
<div class="row">
  <div class="col-xl-6 col-lg-8">
    <div class="card shadow-sm">
      <div class="card-header">
        <h5 class="mb-0">{{ title }}</h5>
      </div>
      <div class="card-body">
        {% crispy form %}
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

```html title="hello_app/templates/hello_app/shopping_confirm_delete.html"
{% extends 'layouts/dashboard.html' %}

{% block topbar_title %}Видалити список{% endblock %}

{% block content %}
<div class="row">
  <div class="col-md-6">
    <div class="card shadow-sm border-danger">
      <div class="card-header bg-danger bg-opacity-10 text-danger">
        <h5 class="mb-0"><i class="bi bi-exclamation-triangle me-2"></i>Видалення списку</h5>
      </div>
      <div class="card-body">
        <p>Видалити список <strong>«{{ sl.title }}»</strong> разом із усіма товарами?</p>
        <p class="text-muted small">Цю дію неможливо скасувати.</p>
        <form method="post" class="d-flex gap-2 mt-3">
          {% csrf_token %}
          <button type="submit" class="btn btn-danger">
            <i class="bi bi-trash me-1"></i>Так, видалити
          </button>
          <a href="{% url 'hello_app:shopping_detail' sl.pk %}" class="btn btn-outline-secondary">
            Скасувати
          </a>
        </form>
      </div>
    </div>
  </div>
</div>
{% endblock %}
```

**Спільний доступ** — одна форма для списків справ і покупок:

```html title="hello_app/templates/hello_app/share_form.html"
{% extends 'layouts/dashboard.html' %}
{% load crispy_forms_tags %}

{% block topbar_title %}Поділитись списком{% endblock %}

{% block content %}
<div class="row">
  <div class="col-lg-7">

    <div class="card shadow-sm mb-3">
      <div class="card-header">
        <h5 class="mb-0">
          <i class="bi bi-share me-2"></i>Поділитись: <strong>{{ obj.title }}</strong>
        </h5>
      </div>
      <div class="card-body">
        {% if error %}
        <div class="alert alert-danger py-2 small">
          <i class="bi bi-exclamation-circle me-1"></i>{{ error }}
        </div>
        {% endif %}

        <p class="text-muted small mb-3">
          Введи ім'я користувача — він отримає доступ до цього списку.
        </p>

        {% crispy form %}
      </div>
    </div>

    {% if shared_with %}
    <div class="card shadow-sm">
      <div class="card-header">
        <h6 class="mb-0"><i class="bi bi-people me-2"></i>Хто має доступ</h6>
      </div>
      <ul class="list-group list-group-flush">
        {% for user in shared_with %}
        <li class="list-group-item d-flex justify-content-between align-items-center">
          <span><i class="bi bi-person me-2"></i>{{ user.username }}</span>
          <form method="post" class="mb-0">
            {% csrf_token %}
            <input type="hidden" name="username" value="{{ user.username }}">
            <input type="hidden" name="action" value="remove">
            <button type="submit" class="btn btn-sm btn-outline-danger">
              <i class="bi bi-person-dash me-1"></i>Забрати доступ
            </button>
          </form>
        </li>
        {% endfor %}
      </ul>
    </div>
    {% else %}
    <p class="text-muted small">Ще ніхто не має доступу до цього списку.</p>
    {% endif %}

  </div>

  <div class="col-lg-5">
    {% if obj_type == 'todo' %}
    <a href="{% url 'hello_app:todo_detail' obj.pk %}" class="btn btn-outline-secondary w-100">
      <i class="bi bi-arrow-left me-1"></i>Назад до списку
    </a>
    {% else %}
    <a href="{% url 'hello_app:shopping_detail' obj.pk %}" class="btn btn-outline-secondary w-100">
      <i class="bi bi-arrow-left me-1"></i>Назад до списку
    </a>
    {% endif %}
  </div>
</div>
{% endblock %}
```

### С14 — Статика: CSS

Коренева статика проєкту (`STATICFILES_DIRS`):

```css title="static/css/project.css"
/* project.css — Глобальні CSS-змінні для CrispyNotes
   Це project-level static (STATICFILES_DIRS).
   App-level static: hello_app/static/hello_app/css/app.css
*/
:root {
  --sidebar-width: 260px;
  --topbar-height: 56px;
}
```

Статика застосунку — темна тема поверх Bootstrap:

```css title="hello_app/static/hello_app/css/app.css"
/*
 * app.css — головний CSS файл CrispyNotes (темна тема)
 *
 * Bootstrap 5.3 dark mode активується через data-bs-theme="dark" на <html>.
 * Тут — кастомізація поверх Bootstrap: кольорові токени, типографіка, картки.
 *
 * Структура:
 *   1. CSS Custom Properties (dark palette)
 *   2. Layout (body, topbar)
 *   3. Sidebar
 *   4. Main Content
 *   5. Note Cards
 *   6. Crispy Forms tweaks
 *   7. Focus & Accessibility
 *   8. Scrollbar
 */

/* ══════════════════════════════════════════════════════════
   1. CSS CUSTOM PROPERTIES (dark palette)
   ══════════════════════════════════════════════════════════ */
:root {
    --sidebar-bg:          #16161e;
    --sidebar-hover:       rgba(255,255,255,0.06);
    --sidebar-border:      rgba(255,255,255,0.07);
    --sidebar-label:       #6060a0;
    --sidebar-accent:      #7c6efa;
    --sidebar-active-bg:   rgba(124,110,250,0.15);

    --topbar-bg:           #0f0f18;
    --main-bg:             #1a1a27;
    --card-bg:             #1e1e2e;
    --card-border:         rgba(255,255,255,0.08);
    --card-hover-border:   rgba(124,110,250,0.55);

    --text-primary:        #e2e8f0;
    --text-secondary:      #9a9ac0;  /* WCAG 4.5:1 на #1e1e2e */
    --accent:              #7c6efa;
    --focus-ring:          0 0 0 3px rgba(124,110,250,0.35);
}

/* ══════════════════════════════════════════════════════════
   2. LAYOUT
   ══════════════════════════════════════════════════════════ */
body {
    background: var(--main-bg) !important;
    color: var(--text-primary);
    /* §1 Typography: 16px base, 1.6 line-height */
    font-size: 1rem;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

/* §8 Focus ring — WCAG 2.1 доступність */
:focus-visible {
    outline: none;
    box-shadow: var(--focus-ring);
    border-radius: 4px;
}

.topbar {
    min-height: 56px;
    background: var(--topbar-bg) !important;
    border-bottom: 1px solid var(--sidebar-border) !important;
}

/* ══════════════════════════════════════════════════════════
   3. SIDEBAR
   ══════════════════════════════════════════════════════════ */
.sidebar {
    background: var(--sidebar-bg) !important;
    border-right: 1px solid var(--sidebar-border);
    flex-shrink: 0;
}

.sidebar-label {
    /* §1 Typography: мінімум 0.7rem для section labels */
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: var(--sidebar-label) !important;
}

.sidebar .nav-link {
    color: #9898c8 !important;
    padding: 0.42rem 1rem;
    border-radius: 5px;
    margin: 1px 6px;
    /* §8 Без layout-shift на hover */
    transition: background 0.12s, color 0.12s;
    font-size: 0.875rem;
}

.sidebar .nav-link:hover {
    background: var(--sidebar-hover);
    color: #d8d8f8;
}

.sidebar .nav-link.active {
    background: var(--sidebar-active-bg) !important;
    color: var(--accent) !important;
    border-left: 3px solid var(--accent);
    padding-left: calc(1rem - 3px);  /* компенсуємо border */
}

.sidebar hr {
    border-color: var(--sidebar-border);
    margin: 0.4rem 0;
}

/* ══════════════════════════════════════════════════════════
   4. MAIN CONTENT
   ══════════════════════════════════════════════════════════ */
/* §1 Візуальна ієрархія: заголовок сторінки */
.page-title {
    font-size: 1.2rem;
    font-weight: 600;
    line-height: 1.3;
    color: var(--text-primary);
}

/* ══════════════════════════════════════════════════════════
   5. NOTE CARDS
   ══════════════════════════════════════════════════════════ */
.note-card {
    background: var(--card-bg) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 10px;
    transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}

.note-card:hover {
    transform: translateY(-2px);
    border-color: var(--card-hover-border) !important;
    box-shadow: 0 6px 24px rgba(124,110,250,0.15) !important;
}

/* §1 Типографіка: заголовок картки */
.note-card .card-title a {
    font-size: 0.95rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
    text-decoration: none;
}

.note-card .card-title a:hover {
    color: var(--accent);
}

/* §1 Контраст: текст превью нотатки */
.note-card .card-text {
    color: var(--text-secondary) !important;
    font-size: 0.85rem;
    line-height: 1.55;
}

.note-card .card-footer {
    background: rgba(255,255,255,0.03) !important;
    border-top: 1px solid var(--card-border) !important;
}

/* ══════════════════════════════════════════════════════════
   6. CRISPY FORMS TWEAKS
   ══════════════════════════════════════════════════════════ */
fieldset legend {
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.03em;
    padding-bottom: 0.4rem;
    border-bottom: 1px solid var(--card-border);
    margin-bottom: 1rem;
}

/* ══════════════════════════════════════════════════════════
   7. SCROLLBAR (webkit)
   ══════════════════════════════════════════════════════════ */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.12); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.2); }

/* ══════════════════════════════════════════════════════════
   8. UTILITY
   ══════════════════════════════════════════════════════════ */
pre code {
    font-size: 0.82rem;
}
```

### С15 — Тести: `hello_app/tests.py`

Перевіряють саме шар форм і шаблонів: гостя перекидає на вхід, crispy-форма малює три `fieldset`, записники у формі — лише свої, нотатка створюється з `is_pinned`, sidebar є на кожній сторінці.

```python title="hello_app/tests.py"
"""Тести шару форм і шаблонів: login, crispy-форма, context processor, закріплення.

Повне тестування проєкту (сервіси, selectors, Selenium) — урок 42.

    python manage.py test
"""
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import NoteForm
from .models import Note, Notebook


class NotesTestCase(TestCase):
    def setUp(self):
        self.olena = User.objects.create_user("olena", password="pass-12345")
        self.bob = User.objects.create_user("bob", password="pass-12345")
        self.client.login(username="olena", password="pass-12345")


class LoginRequiredTests(TestCase):
    def test_anonymous_is_redirected_to_login(self):
        response = self.client.get(reverse("hello_app:note_list"))
        self.assertRedirects(response, "/accounts/login/?next=/notes/", fetch_redirect_response=False)


class CrispyFormTests(NotesTestCase):
    def test_form_page_renders_layout(self):
        html = self.client.get(reverse("hello_app:note_create")).content.decode()
        self.assertIn('id="note-form"', html)
        self.assertEqual(html.count("<fieldset"), 3)
        self.assertIn("Зберегти нотатку", html)

    def test_notebook_choices_are_filtered_by_user(self):
        Notebook.objects.create(user=self.olena, title="Робота")
        Notebook.objects.create(user=self.bob, title="Чуже")
        form = NoteForm(user=self.olena)
        self.assertEqual([nb.title for nb in form.fields["notebook"].queryset], ["Робота"])


class NoteCreateTests(NotesTestCase):
    def test_create_redirects_to_detail(self):
        response = self.client.post(reverse("hello_app:note_create"), {"title": "План", "priority": "2"})
        note = Note.objects.get(title="План")
        self.assertRedirects(response, reverse("hello_app:note_detail", args=[note.pk]))
        self.assertEqual(note.user, self.olena)

    def test_is_pinned_is_saved_on_create(self):
        self.client.post(reverse("hello_app:note_create"), {"title": "Важливе", "priority": "2", "is_pinned": "on"})
        self.assertTrue(Note.objects.get(title="Важливе").is_pinned)


class SidebarContextTests(NotesTestCase):
    def test_sidebar_is_in_every_page(self):
        Notebook.objects.create(user=self.olena, title="Робота")
        response = self.client.get(reverse("hello_app:note_list"))
        self.assertEqual([nb.title for nb in response.context["sidebar_notebooks"]], ["Робота"])
```

```
python manage.py test
```

Має закінчитись `OK` (6 тестів).

### С16 — Запуск і перевірка

```
python manage.py createsuperuser
```

```
python manage.py runserver
```

1. Відкрий http://127.0.0.1:8000/ → «Увійти» → на сторінці входу «Зареєструватись», створи користувача.
2. Створи записник і тег — вони з'являться в sidebar на **кожній** сторінці (це context processor).
3. Створи нотатку: форма з трьома блоками — це `Layout` з `forms.py`, а в шаблоні лише `{% crispy form %}`.
4. Відправ форму з порожнім заголовком — crispy сам покаже помилку під полем.
5. Створи список справ, додай пункти, відміть виконані; поділись списком з іншим користувачем.
6. Зайди в `/admin/` під суперкористувачем — там усі моделі.

<!-- FULL-BUILD:END -->

## Структура файлів

```
crispy_notes_project/
│
├── requirements.txt              ← django-crispy-forms, crispy-bootstrap5, debug-toolbar
│
├── hello_project/
│   ├── settings.py               ← CRISPY_TEMPLATE_PACK, context_processors, MESSAGE_TAGS
│   └── urls.py                   ← accounts/ (login/logout) + hello_app/ + debug_toolbar
│
├── hello_app/
│   ├── models.py                 ← Note, Notebook, Tag, TodoList, TodoItem,
│   │                                ShoppingList, ShopItem, Reminder
│   ├── services.py               ← create/update/delete для всіх моделей
│   ├── selectors.py              ← get_user_notes, get_user_notebooks, get_user_tags,
│   │                                get_todo_lists, get_shopping_lists...
│   ├── context_processors.py     ← sidebar_context → notebooks, tags,
│   │                                todo_count, shopping_count (+ OperationalError guard)
│   ├── forms.py                  ← ★ NoteForm, NotebookForm, TagForm,
│   │                                TodoListForm, TodoItemForm (form_tag=False),
│   │                                ShoppingListForm, ShopItemForm (form_tag=False),
│   │                                ReminderForm, ShareForm
│   ├── views.py                  ← note CRUD + todo CRUD + shopping CRUD + reminders + register
│   ├── urls.py
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   └── 0002_shoppinglist_shared_with_todolist_shared_with.py  ← M2M shared_with
│   └── templates/hello_app/
│       ├── note_list.html            ← extends layouts/dashboard.html
│       ├── note_detail.html          ← з inline ReminderForm (form_action у view)
│       ├── note_form.html            ← Tier 3: {% crispy form %}  ★
│       ├── note_confirm_delete.html
│       ├── notebook_list.html
│       ├── notebook_form.html        ← {% crispy form %}
│       ├── tag_form.html             ← {% crispy form %}
│       ├── todo_list.html            ← мої + спільні списки справ
│       ├── todo_detail.html          ← inline TodoItemForm (form_tag=False)
│       ├── todo_form.html            ← {% crispy form %}
│       ├── todo_confirm_delete.html
│       ├── shopping_list.html
│       ├── shopping_detail.html      ← inline ShopItemForm (form_tag=False)
│       ├── shopping_form.html        ← {% crispy form %}
│       ├── shopping_confirm_delete.html
│       └── share_form.html           ← ShareForm (додати юзера до shared_with)
│
└── templates/                    ← ГЛОБАЛЬНІ шаблони (DIRS в settings)
    ├── base.html                      ← Рівень 1: HTML5 + Bootstrap CDN
    ├── layouts/
    │   └── dashboard.html             ← Рівень 2: Sidebar (НОТАТКИ/ЗАДАЧІ/ТЕГИ) + Topbar
    ├── registration/
    │   ├── login.html                 ← Bootstrap card, посилання на register
    │   └── register.html             ← реєстрація нового користувача
    └── components/
        ├── pagination.html            ← Bootstrap pagination
        ├── empty_state.html           ← "немає даних" placeholder
        └── confirm_modal.html         ← Bootstrap modal для delete
```

---

## Підсумок: що і де вчити

| Концепція | Де дивитись у коді |
|-----------|-------------------|
| **Template Inheritance** | `base.html` → `layouts/dashboard.html` → `note_list.html` |
| **FormHelper + Layout** | `hello_app/forms.py` — `NoteForm.__init__` |
| **3 рівні форм** | Крок 5 (Tier 1) · `django_bootstrap_project` (Tier 2) · `/notes/new/` (Tier 3) |
| **form_tag = False** | `forms.py` — `TodoItemForm`, `ShopItemForm` (inline forms) |
| **Context Processor** | `hello_app/context_processors.py` + `settings.py TEMPLATES` |
| **OperationalError guard** | `context_processors.py` — `try/except` для нових таблиць |
| **Active nav state** | `dashboard.html` — `request.resolver_match.url_name` |
| **Sidebar секції** | `dashboard.html` — НОТАТКИ / ЗАДАЧІ / ТЕГИ з `sidebar-label` |
| **M2M shared_with** | `models.py` `TodoList.shared_with` + міграція 0002 |
| **Django Messages** | `dashboard.html` блок `{% if messages %}` + `settings.py MESSAGE_TAGS` |
| **Components** | `templates/components/` + `{% include %}` у сторінках |
| **Services/Selectors** | `services.py` / `selectors.py` (детально — урок 45 і [крок 3 книги](https://nikoriakviktor.github.io/notes_chat_app/tutorials/03_crud_and_architecture/)) |

---

## Документація

| Файл | Опис |
|------|------|
| [`../DESIGN_FOUNDATIONS.md`](https://nikoriakviktor.github.io/notes_chat_app/05_frontend_and_templates/design_foundations_full/) | UX, CRAP, Bootstrap, ієрархія шаблонів, Crispy — теорія |
| [`../CRISPY_FORMS.md`](https://nikoriakviktor.github.io/notes_chat_app/04_forms_and_validation/crispy_forms_full/) | Повний довідник: FormHelper, Layout, Bootstrap компоненти, Dynamic API |
| [`../ADVANCED_TEMPLATES.md §3`](https://nikoriakviktor.github.io/notes_chat_app/05_frontend_and_templates/advanced_templates_full/) | FormHelper + Layout — деталі |
| [`../ADVANCED_TEMPLATES.md §5`](https://nikoriakviktor.github.io/notes_chat_app/05_frontend_and_templates/advanced_templates_full/) | SaaS Dashboard Architecture |
| [`hello_project/README.md`](../../lesson_34_django_intro/hello_project/README.md) уроку 34 | проєкт, модель, міграції, ORM — фундамент цього проєкту |

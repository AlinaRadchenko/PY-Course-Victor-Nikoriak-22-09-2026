# Селектори і сервіси: хто читає базу, хто її змінює

> Довідник до [README проєкту](../README.md) і до презентації
> [«Селектори і сервіси»](../../Селектори%20і%20сервіси.html) у папці уроку.
> Загальна картина проєкту — [ARCHITECTURE.md](ARCHITECTURE.md).
>
> Увесь код — з реальних файлів `hello_app/selectors.py`, `hello_app/services.py`, `hello_app/views.py`, `hello_app/tests.py`.
> Глибше ця тема — в уроці 45 і в Django-книзі: [Services і selectors](https://nikoriakviktor.github.io/notes_chat_app/06_application_architecture/services_selectors_full/).

## Зміст

1. [Проблема: view, яка робить усе](#1-проблема-view-яка-робить-усе)
2. [Рішення: кожному шару — одне питання](#2-рішення-кожному-шару--одне-питання)
3. [Картка селектора і картка сервісу](#3-картка-селектора-і-картка-сервісу)
4. [Як view їх викликає](#4-як-view-їх-викликає)
5. [Усі селектори](#5-усі-селектори)
6. [Усі сервіси](#6-усі-сервіси)
7. [Транзакції і тести без HTTP](#7-транзакції-і-тести-без-http)
8. [Де проєкт порушує власне правило](#8-де-проєкт-порушує-власне-правило)
9. [Коли це зайве](#9-коли-це-зайве)
10. [Перевір себе і вправа](#10-перевір-себе-і-вправа)

---

## 1. Проблема: view, яка робить усе

У `django_bootstrap_project` view створення нотатки коротка: `form.save()` — і готово. Там це правильно.
Але тут нотатка має власника, записник і теги, і до створення додаються правила.
Ось як виглядала б та сама view, якби все писати в ній:

```python
@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, user=request.user)
        if form.is_valid():
            with transaction.atomic():
                note = Note.objects.create(
                    user=request.user,
                    title=form.cleaned_data['title'],
                    content=form.cleaned_data.get('content', ''),
                    priority=form.cleaned_data.get('priority', 1),
                    notebook=form.cleaned_data.get('notebook'),
                    is_pinned=form.cleaned_data.get('is_pinned', False),
                )
                tags = form.cleaned_data.get('tags')
                if tags:
                    own_tags = Tag.objects.filter(id__in=[t.id for t in tags], user=request.user)
                    note.tags.set(own_tags)
            messages.success(request, f'✅ Нотатку "{note.title}" створено!')
            return redirect('hello_app:note_detail', pk=note.pk)
    else:
        form = NoteForm(user=request.user)
    return render(request, 'hello_app/note_form.html', {'form': form, 'title': 'Нова нотатка', 'action': 'Створити'})
```

Вона працює. Що з нею не так:

| Вада | Як проявиться |
|---|---|
| Правило «теги тільки свої» написане у view | в уроці 36 з'явиться API — і правило доведеться **переписати** там ще раз. Забудеш — дірка |
| Щоб перевірити правило, треба HTTP | тест мусить логінитись, збирати POST, розбирати відповідь — заради трьох рядків логіки |
| У view змішано чотири справи | HTTP, перевірка даних, правила, запис у базу — читати важко, змінювати страшно |
| Запити розкидані по views | один список нотаток у трьох місцях фільтрується трохи по-різному; N+1 лікуєш у кожному окремо |

## 2. Рішення: кожному шару — одне питання

```mermaid
flowchart TD
    U["urls.py<br/>яка адреса → яка view"]
    V["views.py<br/>HTTP: request → response"]
    F["forms.py<br/>чи правильні дані?"]
    SEL["selectors.py<br/>ЩО ПОКАЗАТИ? тільки читання"]
    SVC["services.py<br/>ЩО ЗРОБИТИ? запис і правила"]
    M["models.py · ORM"]
    DB[("db.sqlite3")]
    T["шаблони<br/>як це виглядає"]
    U --> V
    V -- "request.POST" --> F
    F -- "cleaned_data" --> V
    V -- "user, фільтри" --> SEL
    V -- "прості аргументи" --> SVC
    SEL -- "QuerySet / об'єкт" --> V
    SVC -- "об'єкт / (ok, причина)" --> V
    SEL --> M
    SVC --> M
    M --> DB
    V -- "context" --> T
```

| Шар | Файл | Питання, на яке відповідає | Чого не робить |
|---|---|---|---|
| HTTP | `views.py` | що прийшло і що відповісти? | не пише запитів і правил |
| Перевірка | `forms.py` | чи можна довіряти цим даним? | не зберігає |
| Читання | `selectors.py` | що показати? | нічого не змінює |
| Запис | `services.py` | що зробити і за якими правилами? | не знає про HTTP |
| Дані | `models.py` | як це лежить у базі? | не знає, хто питає |

**Правило залежностей — стрілки тільки вниз.** View знає про selectors і services. Selectors і services **не знають** про view:
у них немає `request`, `redirect`, `messages`, `render`. Саме тому їх можна викликати звідки завгодно.

## 3. Картка селектора і картка сервісу

**Селектор**

| | |
|---|---|
| **Що це за річ** | функція, яка дістає дані з бази для показу |
| **Що знає** | які поля й зв'язки потрібні сторінці; як не зробити N+1 |
| **Що вміє** | фільтрувати за власником, сортувати, підтягувати пов'язане (`select_related`, `prefetch_related`), рахувати (`annotate`) |
| **Правила** | приймає прості аргументи (`user`, `pk`, фільтри), повертає QuerySet, об'єкт або `None`; завжди фільтрує за `user` |
| **Чого не робить** | не викликає `.save()`, `.create()`, `.update()`, `.delete()`; не бачить `request`; не повертає `HttpResponse` |

**Сервіс**

| | |
|---|---|
| **Що це за річ** | функція, яка змінює дані і стежить за бізнес-правилами |
| **Що знає** | правила предметної області: «теги тільки свої», «записник за замовчуванням один», «не можна поділитись із собою» |
| **Що вміє** | створити, змінити, видалити; кілька змін разом — у `transaction.atomic()` |
| **Правила** | приймає вже перевірені дані (`form.cleaned_data`) простими аргументами; повертає об'єкт або `(ok, причина)` |
| **Чого не робить** | не перевіряє формат (це форма); не робить `redirect`, не пише `messages`; не приймає `request` і форму |

Ці самі правила записані в коментарі вгорі кожного з двох файлів.

**Правило сортування «куди покласти рядок»:**

| Рядок | Куди |
|---|---|
| `request.method`, `request.GET.get('q')`, `redirect(...)`, `messages.success(...)`, `render(...)` | view |
| «заголовок обов'язковий», «назва тегу — малими літерами» | форма |
| `Note.objects.filter(user=user).select_related('notebook')` | selector |
| `Note.objects.create(...)`, `note.tags.set(...)`, «чужі теги відкинути» | service |

## 4. Як view їх викликає

### Читання: `GET /notes/`

`views.note_list` (скорочено) — бере з запиту рядки, викликає три селектори, віддає шаблону:

```python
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
    ...
})
```

Селектор `get_user_notes`:

```python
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
```

Скільки запитів у базу: **2 на будь-яку кількість нотаток** — нотатки разом із записниками (JOIN) і всі теги одним запитом.
Це перевіряє тест `test_get_user_notes_has_no_n_plus_one` через `assertNumQueries(2)`.

### Запис: `POST /notes/new/`

`views.note_create` — реальний код:

```python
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
```

Сервіс `create_note`:

```python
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
```

Що реально йде в базу, коли нотатку створюють із тегами (6 запитів, знято з SQLite):

```
BEGIN
INSERT INTO "hello_app_note" (...) VALUES (...) RETURNING "id"
SELECT ... FROM "hello_app_tag" WHERE ("id" IN (...) AND "user_id" = ...)
SELECT ... FROM "hello_app_note_tags" WHERE ...
INSERT OR IGNORE INTO "hello_app_note_tags" ("note_id", "tag_id") VALUES (...)
COMMIT
```

```mermaid
sequenceDiagram
    participant B as Браузер
    participant V as views.note_create
    participant F as NoteForm
    participant S as services.create_note
    participant DB as База
    B->>V: POST /notes/new/ (рядки)
    V->>F: NoteForm(request.POST, user=request.user)
    V->>F: is_valid()
    F-->>V: True + cleaned_data
    V->>S: create_note(user=…, title=…, tag_ids=…)
    S->>DB: BEGIN, INSERT note, INSERT теги, COMMIT
    S-->>V: note
    V-->>B: 302 → /notes/42/ + повідомлення
```

### Запис, у якому сервіс каже «ні»: `POST /todo/5/share/`

Форма перевірила лише формат (ім'я не порожнє). Чи **можна** ділитися — вирішує сервіс:

```python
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
```

View лише переводить відповідь сервісу на мову HTTP:

```python
ok, msg = services.share_todo_list(todo, username)
if ok:
    messages.success(request, f'✅ Список поділено з «{username}».')
else:
    error = msg
```

Сервіс **повертає причину**, а не пише `messages.error(...)`: він не знає, хто його викликав — сторінка, API чи тест.

## 5. Усі селектори

`hello_app/selectors.py` — 12 функцій.

| Функція | Що повертає |
|---|---|
| **Нотатки** | |
| `get_user_notes(user, *, archived=False, notebook=None, tag=None, search=None)` | нотатки для списку `/notes/`: закріплені → за пріоритетом → нові зверху; записник і теги — без N+1 |
| `get_note_detail(user, note_id)` | одна нотатка із записником, тегами і майбутніми нагадуваннями (`note.upcoming_reminders`); чужа або відсутня → `Note.DoesNotExist` |
| `get_pinned_notes(user, limit=5)` | закріплені неархівні нотатки. **Ніде не викликається** |
| **Записники і теги** | |
| `get_user_notebooks(user)` | записники з лічильником `note_count` (архівні не рахуються) |
| `get_user_tags(user)` | теги за алфавітом з `note_count` — для sidebar |
| **Списки справ** | |
| `get_user_todo_lists(user)` | власні списки з `total_items` і `done_items`; незавершені зверху |
| `get_shared_todo_lists(user)` | списки, якими з користувачем поділились |
| `get_todo_list_detail(user, pk)` | список з пунктами для власника або гостя; немає доступу → `None` |
| **Списки покупок** | |
| `get_user_shopping_lists(user)` | власні списки з `total_items` і `pending_items` |
| `get_shared_shopping_lists(user)` | списки, якими поділились |
| `get_shopping_list_detail(user, pk)` | список з товарами для власника або гостя; немає доступу → `None` |
| **Нагадування** | |
| `get_pending_reminders()` | нагадування, час яких настав, а їх ще не надіслано — для майбутньої фонової задачі. **Ніде не викликається** |

Хто викликає селектори: `views.py` і `context_processors.py`.

## 6. Усі сервіси

`hello_app/services.py` — 28 функцій. 🔒 — усередині `transaction.atomic()`.

| Функція | Що робить і яке правило тримає |
|---|---|
| **Нотатки** | |
| `create_note(*, user, title, content='', notebook=None, priority=1, is_pinned=False, tag_ids=None)` 🔒 | створює нотатку і прив'язує теги; **чужі теги мовчки відкидає** |
| `update_note(note, *, title=None, …, tag_ids=None)` | оновлює лише передані поля (`None` = «не чіпати»); `tag_ids` замінює набір тегів |
| `delete_note(note)` | видаляє нотатку (нагадування — каскадом) |
| `toggle_pin_note(note)` | перемикає «закріплено» одним UPDATE. **Ніде не викликається** |
| `archive_note(note)` | позначає архівною. Викликається лише в тесті |
| **Записники і теги** | |
| `create_notebook(*, user, title, color='#4A90E2', is_default=False)` 🔒 | створює записник; **записник за замовчуванням — один**: з попереднього прапорець знімається |
| `update_notebook(notebook, *, title, description='', color, is_default)` 🔒 | оновлює; те саме правило |
| `delete_notebook(notebook)` | видаляє; нотатки лишаються без записника (`SET_NULL`) |
| `create_or_get_tag(*, user, name, color='#808080')` | повертає тег з такою назвою або створює новий |
| **Списки справ** | |
| `create_todo_list(*, user, title, description='')` | створює список |
| `update_todo_list(todo_list, *, title, description='')` | змінює назву й опис |
| `delete_todo_list(todo_list)` | видаляє список з пунктами |
| `complete_todo_list(todo_list)` 🔒 | усі пункти — виконані, список — завершений. **Ніде не викликається** |
| `share_todo_list(todo_list, username)` | дає доступ; **користувач має існувати, ділитися із собою не можна**; повертає `(True, '')` або `(False, причина)` |
| `unshare_todo_list(todo_list, username)` | забирає доступ |
| `add_todo_item(todo_list, *, text, due_date=None)` | додає пункт **у кінець** (`order_position` = найбільший + 1) |
| `toggle_todo_item(item)` | перемикає «виконано» одним UPDATE |
| `delete_todo_item(item)` | видаляє пункт |
| **Списки покупок** | |
| `create_shopping_list(*, user, title, store_name='')` | створює список |
| `update_shopping_list(shopping_list, *, title, store_name='')` | змінює назву й магазин |
| `delete_shopping_list(shopping_list)` | видаляє список з товарами |
| `share_shopping_list(shopping_list, username)` | як `share_todo_list` |
| `unshare_shopping_list(shopping_list, username)` | забирає доступ |
| `add_shop_item(shopping_list, *, name, quantity=1, unit='шт', estimated_price=None)` | додає товар |
| `toggle_shop_item_purchased(item)` | перемикає «куплено» |
| `delete_shop_item(item)` | видаляє товар |
| **Нагадування** | |
| `create_reminder(*, note, remind_at, message='', repeat_pattern='none')` | створює нагадування до нотатки |
| `delete_reminder(reminder)` | видаляє нагадування |

> Зірочка `*` у підписі означає «далі тільки іменовані аргументи»: `services.create_note(user=…, title=…)`.
> Так у виклику завжди видно, що є що, і неможливо переплутати порядок.

Хто викликає сервіси: тільки `views.py` (і тести).

## 7. Транзакції і тести без HTTP

### Транзакція: або все, або нічого

`create_notebook` робить дві зміни: знімає прапорець зі старого записника і створює новий.

```python
def create_notebook(*, user, title, color='#4A90E2', is_default=False):
    with transaction.atomic():
        if is_default:
            Notebook.objects.filter(user=user, is_default=True).update(is_default=False)
        return Notebook.objects.create(user=user, title=title, color=color, is_default=is_default)
```

Без `transaction.atomic()` можливий збій посередині: прапорець зі старого вже зняли, а новий записник не створився —
у користувача **жодного** записника за замовчуванням. З транзакцією перша зміна скасується разом із другою.

Транзакції в проєкті: `create_note`, `create_notebook`, `update_notebook`, `complete_todo_list`.
Транзакція живе в сервісі, а не у view: тільки сервіс знає, які зміни мають статися разом.

### Тест без HTTP

Правило «чужі теги відкидаються» перевіряється викликом функції — без клієнта, URL, форми і шаблону:

```python
class ServiceTests(TestCase):
    """Бізнес-правила перевіряємо без HTTP: немає self.client, немає URL — лише виклик функції."""

    def setUp(self):
        self.olena = User.objects.create_user("olena", password="pass-12345")
        self.bob = User.objects.create_user("bob", password="pass-12345")

    def test_create_note_ignores_foreign_tags(self):
        own = Tag.objects.create(user=self.olena, name="робота")
        foreign = Tag.objects.create(user=self.bob, name="чужий")
        note = services.create_note(user=self.olena, title="План", tag_ids=[own.id, foreign.id])
        self.assertEqual([tag.name for tag in note.tags.all()], ["робота"])
```

Запусти тільки тести шарів:

```
python manage.py test hello_app.tests.ServiceTests hello_app.tests.SelectorTests
```

Усі тести проєкту:

```
python manage.py test
```

Справжній вивід:

```
Found 14 test(s).
..............
----------------------------------------------------------------------
Ran 14 tests in 3.274s

OK
```

| Клас | Тестів | Як перевіряє |
|---|---|---|
| `LoginRequiredTests`, `CrispyFormTests`, `NoteCreateTests`, `SidebarContextTests` | 6 | через HTTP: тестовий клієнт відкриває сторінки |
| `ServiceTests` | 5 | прямий виклик сервісу |
| `SelectorTests` | 3 | прямий виклик селектора + `assertNumQueries` |

## 8. Де проєкт порушує власне правило

Проєкт навчальний і ріс поступово. Ось місця, де шари «протікають». Вони **не виправлені навмисно** — це матеріал для вправ.

### Запити і логіка, що лишились у view

| Де | Що не так | Як мало б бути |
|---|---|---|
| `views.note_list` | `Tag.objects.get(id=…, user=request.user)` і `Notebook.objects.get(…)` прямо у view | селектори `get_user_tag(user, pk)`, `get_user_notebook(user, pk)` |
| `note_edit`, `note_delete`, `notebook_edit`, `todo_list_share` та інші | `get_object_or_404(Model, pk=pk, user=request.user)` — запит у view | селектор, який повертає об'єкт або `None` |
| `views.notebook_create` | поле `description` view зберігає сама: у `services.create_notebook` немає такого параметра | додати параметр у сервіс |
| `todo_item_toggle`, `shop_item_toggle` | перевірка «власник або гість» написана у view | селектор `get_todo_item_for_user(user, pk)` |
| `views.shopping_list_detail` | суму `total_price` рахує view | селектор або метод моделі |
| `context_processors.sidebar_context` | лічильники списків — запитами до моделей, в обхід `selectors.py` | два селектори-лічильники |

### Непослідовність

| Що | Деталі |
|---|---|
| Два способи сказати «не знайдено» | `get_note_detail` кидає `Note.DoesNotExist`, а `get_todo_list_detail` повертає `None`. View мусить пам'ятати, де який |
| Невикористані функції | `get_pinned_notes`, `get_pending_reminders`, `toggle_pin_note`, `complete_todo_list` ніхто не викликає; `archive_note` — лише тест |

### Відомі помилки

| Помилка | Як відтворити | Причина |
|---|---|---|
| **500 на сторінці списку у власника** | поділись списком справ (або покупок) із **двома** користувачами і відкрий його як власник → `MultipleObjectsReturned` | у `get_todo_list_detail` і `get_shopping_list_detail` фільтр `Q(user=user) \| Q(shared_with=user)` через JOIN повертає рядок кілька разів; бракує `.distinct()` |
| **Записник не можна прибрати з нотатки** | відредагуй нотатку, вибери «Без записника», збережи — записник лишився | у `update_note` значення `notebook=None` означає «не чіпати» |
| **Пошук не знаходить «План» за запитом «пла»** | створи нотатку «План», шукай `пла` | у SQLite `icontains` не вміє порівнювати кирилицю без урахування регістру. У PostgreSQL працює |
| Попередження при запуску | `RemovedInDjango60Warning` про `CheckConstraint(check=…)` | у Django 5.1+ параметр називається `condition=` |

## 9. Коли це зайве

Шари — не безкоштовні: більше файлів, більше стрибків при читанні коду.

| Залиш `form.save()` у view, якщо… | Виноси в selectors/services, якщо… |
|---|---|
| одна модель, без власника і правил | є правила, які легко забути («тільки свої», «лише один») |
| ту саму дію викликає одне місце | ту саму дію викликатимуть сторінка, API, команда, бот |
| CRUD «як є» | одна дія змінює кілька таблиць |
| прототип на вечір | проєкт ростиме |

`django_bootstrap_project` — приклад першого стовпчика: там `form.save()` у view, і це правильно.

**Куди це росте.** Той самий `services.create_note(...)` без змін викличуть:

```mermaid
flowchart LR
    W["views.py<br/>сторінка сайту"] --> S["services.create_note()"]
    A["API · урок 36<br/>DRF serializer"] --> S
    C["management command<br/>імпорт із файла"] --> S
    T["Telegram-бот"] --> S
    X["тест"] --> S
    S --> DB[("База")]
```

Правило «теги тільки свої» написане один раз — і діє для всіх п'яти.

## 10. Перевір себе і вправа

1. Чому сервіс не приймає `request`?
2. Де перевіряється «заголовок не порожній», а де — «не можна поділитись із собою»? Чому не в одному місці?
3. Скільки запитів зробить `get_user_notes` для 5 нотаток? А для 500?
4. Що станеться з базою, якщо `create_note` впаде на рядку `note.tags.set(...)`?
5. Чому `share_todo_list` повертає `(False, 'причина')`, а не викликає `messages.error`?

<details>
<summary>Відповіді</summary>

1. Щоб його можна було викликати без HTTP: з тесту, API, команди. `request` є тільки у view.
2. Формат — у формі (`is_valid()`), бізнес-правило — у сервісі. Форма не знає, чий це список; сервіс знає.
3. Два і два: кількість запитів не залежить від кількості нотаток (`select_related` + `prefetch_related`).
4. Нічого: `transaction.atomic()` скасує і створення нотатки.
5. Сервіс не знає про HTTP. Причину він повертає, а як її показати — вирішує той, хто викликав.

</details>

**Вправа: виправ помилку «спочатку тест».**

1. У `hello_app/tests.py` в клас `SelectorTests` додай тест: Олена ділиться списком із Бобом **та** Іваном і викликає `selectors.get_todo_list_detail(self.olena, todo.pk)`.
2. Запусти тести — побачиш `MultipleObjectsReturned`.

```
python manage.py test hello_app.tests.SelectorTests
```

3. Виправ селектор у `hello_app/selectors.py` (підказка: `.distinct()` перед `.get(...)`).
4. Запусти тести знову — має бути `OK`.
5. Зверни увагу: ти знайшов і виправив помилку, **жодного разу не відкривши браузер**.

**Ще дві вправи:** перенеси лічильники з `context_processors.py` у два нові селектори; додай параметр `description` у `services.create_notebook` і прибери збереження з view.

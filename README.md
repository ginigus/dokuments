# База документов (dokuments)

Внутренняя база чертежей, инструкций и техдокументации для цеха. Django + SQLite.

**Возможности:** вход по **одному общему паролю** (для рабочих); адаптивный
интерфейс-карточки (телефон и ПК, светлая/тёмная тема); поиск по названию и
фильтр по категориям; предпросмотр PDF/картинок/txt; учёт станков — у каждого
станка своя страница со всеми его документами и **QR-код** для наклейки (навёл
камеру телефона → открылись документы этого станка). Управление документами
(загрузка/редактирование/удаление) — в разделе администратора `/admin/`.

**Две точки входа:**
- Рабочие: главная — вход по одному паролю (переменная `SITE_PASSWORD`).
- Технолог/админ: `/admin/` — обычная учётка Django (её заводят `createsuperuser`).

## Запуск для разработки

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # учётка для /admin (управление документами)
python manage.py runserver
```

Открыть http://127.0.0.1:8000/ и ввести пароль из `SITE_PASSWORD`
(по умолчанию `zavod2026` — обязательно смените на боевом сервере).

## Запуск на сервере

**Linux-сервер** — см. подробную пошаговую инструкцию в [DEPLOY.md](DEPLOY.md)
(gunicorn + systemd, скрипты `deploy.sh` / `update.sh`, опционально nginx).

**Windows-ПК в цехе** — ниже. Не используйте `runserver` в бою, достаточно waitress:

```bash
pip install waitress
```

Задайте переменные окружения (Windows PowerShell — `$env:DJANGO_DEBUG="False"` и т.д.):

| Переменная               | Пример                          | Зачем                                  |
|--------------------------|---------------------------------|----------------------------------------|
| `DJANGO_SECRET_KEY`      | длинная случайная строка        | подпись сессий; не хранить в коде      |
| `SITE_PASSWORD`          | ваш общий пароль для рабочих     | вход на главную (по умолчанию zavod2026)|
| `DJANGO_DEBUG`           | `False`                         | скрыть трейсбеки на боевом сервере     |
| `DJANGO_ALLOWED_HOSTS`   | `docs-server,192.168.1.50`      | имя/IP сервера в ЛВС (или `*`)         |

Затем:

```bash
python manage.py migrate
python manage.py collectstatic --noinput
waitress-serve --listen=0.0.0.0:80 doc_explorer.wsgi:application
```

Чтобы сервис переживал перезагрузки — обернуть в службу Windows (NSSM) или задачу Планировщика «при старте системы».

## Бэкапы (важно — чертежи в единственном экземпляре)

Резервируйте `db.sqlite3` и папку `media/` (файлы документов). Пример ночной задачи:

```powershell
sqlite3 db.sqlite3 ".backup 'D:\backup\db-$(Get-Date -f yyyy-MM-dd).sqlite3'"
robocopy media \\nas\docs-backup\media /MIR /R:2
```

## Тесты

```bash
python manage.py test documents
```

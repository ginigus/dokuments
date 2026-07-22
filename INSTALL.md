# 📚 Приложение База документов — Полная инструкция

## 📋 Структура файлов

```
documents/
├── __init__.py
├── admin.py           # Регистрация в админ-панели
├── apps.py            # Конфигурация приложения
├── models.py          # Модель Document
├── views.py           # Логика приложения
├── urls.py            # URL маршруты
├── migrations/
│   └── __init__.py
└── templates/
    └── documents/
        ├── base.html      # Base шаблон со стилями
        └── index.html     # Страница со списком документов
```

---

## 🚀 Установка

### 1. Скопировать файлы в проект

```bash
# Создать папку приложения
mkdir -p myproject/documents/migrations
mkdir -p myproject/documents/templates/documents

# Скопировать файлы Python
cp models.py myproject/documents/
cp views.py myproject/documents/
cp urls.py myproject/documents/
cp admin.py myproject/documents/
cp apps.py myproject/documents/

# Создать пустые файлы
touch myproject/documents/__init__.py
touch myproject/documents/migrations/__init__.py

# Скопировать шаблоны
cp base.html myproject/documents/templates/
cp index.html myproject/documents/templates/documents/
```

### 2. Добавить приложение в `settings.py`

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    'documents',  # ← Добавить эту строку
]

# Папка для загруженных файлов
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
```

### 3. Добавить маршруты в главный `urls.py`

```python
# myproject/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('documents/', include('documents.urls')),  # ← Добавить
]

# Для работы загруженных файлов в разработке
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 4. Запустить миграции

```bash
python manage.py makemigrations documents
python manage.py migrate documents
```

### 5. Создать суперпользователя (если ещё нет)

```bash
python manage.py createsuperuser
```

### 6. Запустить сервер

```bash
python manage.py runserver
```

---

## 🌐 Доступ

- **Главная страница документов:** `http://127.0.0.1:8000/documents/`
- **Админ-панель:** `http://127.0.0.1:8000/admin/`

---

## 📝 Функциональность

### Главная страница (`/documents/`)
- ✅ Список всех загруженных документов
- ✅ Кнопка "Загрузить документ" (открывает форму)
- ✅ Поиск по названию в навбаре
- ✅ Фильтрация по категориям

### Кнопка "Просмотр"
- Открывает PDF в новой вкладке

### Кнопка "Удалить"
- С подтверждением удаления
- Удаляет документ и файл с сервера

### Форма загрузки
- Название документа (обязательно)
- Файл (PDF, DOC, DOCX, XLS, XLSX)
- Категория (договор, счёт, отчёт, другое)

---

## 🛡️ Безопасность

- ✅ Проверка прав доступа (`@login_required`)
- ✅ Пользователь может видеть только свои документы
- ✅ CSRF защита
- ✅ Подтверждение удаления

---

## 🎨 Стили

Тёмная тема (GitHub Dark похожа):
- Фоновый цвет: `#0d1117`
- Синие кнопки: `#2f81f7`
- Красные кнопки для удаления: `#da3633`
- Плавные переходы и тени

---

## 📁 Загруженные файлы

Все файлы сохраняются в папке `media/documents/`

Пример структуры:
```
media/
└── documents/
    ├── contract_2024_v1.pdf
    ├── invoice_001.xlsx
    └── report_q3.docx
```

---

## 🔧 Если что-то не работает

### Ошибка: `ModuleNotFoundError: No module named 'documents'`
→ Проверь, что приложение добавлено в `INSTALLED_APPS`

### Ошибка: 404 при попытке просмотра документа
→ Проверь папку `media/` и пути в `settings.py`

### Документы не появляются
→ Запусти:
```bash
python manage.py migrate
```

### Нет доступа к админ-панели
→ Создай суперпользователя:
```bash
python manage.py createsuperuser
```

---

## 💡 Опционально: Кастомизация

### Добавить новую категорию в `models.py`:

```python
CATEGORY_CHOICES = (
    ('договор', 'Договор'),
    ('счёт', 'Счёт'),
    ('отчёт', 'Отчёт'),
    ('счета', 'Счета'),  # ← Новая категория
    ('другое', 'Другое'),
)
```

Потом:
```bash
python manage.py makemigrations documents
python manage.py migrate documents
```

---

**Готово! Приложение полностью функционально и готово к использованию.** ✅

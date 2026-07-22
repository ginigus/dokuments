# ⚡ БЫСТРЫЙ СТАРТ

## 1️⃣ Скопировать все файлы

```bash
# Создать структуру папок
mkdir -p documents/migrations
mkdir -p documents/templates/documents

# Копировать Python файлы
cp models.py admin.py apps.py views.py urls.py documents/
touch documents/__init__.py
touch documents/migrations/__init__.py

# Копировать шаблоны
cp base.html documents/templates/
cp index.html documents/templates/documents/
```

## 2️⃣ Добавить в settings.py

```python
INSTALLED_APPS = [
    # ... существующие
    'documents',
]

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## 3️⃣ Добавить в urls.py

```python
from django.urls import path, include

urlpatterns = [
    # ... существующие
    path('documents/', include('documents.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## 4️⃣ Запустить миграции

```bash
python manage.py makemigrations documents
python manage.py migrate
```

## 5️⃣ Готово! Открыть

```
http://127.0.0.1:8000/documents/
```

---

## 📌 Основные URL'ы

| URL | Описание |
|-----|---------|
| `/documents/` | Главная страница со списком документов |
| `/documents/upload/` | Загрузка нового документа (form) |
| `/documents/document/<id>/view/` | Просмотр документа (PDF) |
| `/documents/document/<id>/delete/` | Удаление документа |

---

## 🎯 Функциональность

✅ Загрузка документов (PDF, DOC, XLS и т.д.)  
✅ Просмотр документов в браузере  
✅ Удаление документов с подтверждением  
✅ Поиск по названию  
✅ Категоризация  
✅ Тёмная тема (GitHub style)  
✅ Полная безопасность (login required)  

---

## 🔐 Безопасность

- Все views защищены `@login_required`
- Пользователь видит только свои документы
- CSRF защита на всех forms
- Подтверждение перед удалением

---

## 🐛 Если не работает

### Ошибка 404 на `/documents/`
```bash
# Проверь что documents в INSTALLED_APPS
# Проверь urls.py - правильно ли подключен documents.urls
# Перезагрузи сервер
```

### Файлы не загружаются
```bash
# Создай папку media
mkdir media

# Проверь MEDIA_ROOT и MEDIA_URL в settings.py
# Проверь права доступа к папке media
```

### Ошибка в админ-панели
```bash
# Создай суперпользователя
python manage.py createsuperuser

# Проверь что 'documents' в INSTALLED_APPS
```

---

**Готово! Наслаждайся приложением** 🎉

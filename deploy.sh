#!/usr/bin/env bash
# Первичная установка на сервере (Linux). Запускать из папки проекта.
set -e

echo ">> Создаю виртуальное окружение и ставлю зависимости..."
python3 -m venv .venv
./.venv/bin/pip install --upgrade pip
./.venv/bin/pip install -r requirements.txt

if [ ! -f .env ]; then
    cp deploy/dokuments.env.example .env
    echo ""
    echo ">> Создан файл .env — ОТРЕДАКТИРУЙТЕ его (ключ, ALLOWED_HOSTS) и запустите deploy.sh снова."
    exit 0
fi

set -a; . ./.env; set +a

echo ">> Применяю миграции и собираю статику..."
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py collectstatic --noinput

echo ""
echo ">> Создайте первого пользователя (саморегистрация отключена):"
./.venv/bin/python manage.py createsuperuser

echo ""
echo ">> Готово. Проверить вручную:"
echo "   ./.venv/bin/gunicorn doc_explorer.wsgi:application --bind 0.0.0.0:8000"
echo "   Постоянно — через systemd: см. DEPLOY.md"

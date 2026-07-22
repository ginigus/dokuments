#!/usr/bin/env bash
# Обновление на сервере: забрать новый код, применить миграции, перезапустить.
set -e

git pull
./.venv/bin/pip install -r requirements.txt
set -a; . ./.env; set +a
./.venv/bin/python manage.py migrate
./.venv/bin/python manage.py collectstatic --noinput
sudo systemctl restart dokuments
echo ">> Обновлено и перезапущено."

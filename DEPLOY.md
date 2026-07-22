# Развёртывание на сервере (Linux)

Пошагово для Ubuntu/Debian-сервера. Приложению нужен только Python 3.12+.
Для Windows-сервера смотрите раздел в [README.md](README.md) (waitress вместо gunicorn).

## Что понадобится на сервере

```bash
sudo apt update && sudo apt install -y python3 python3-venv git
```

## 1. Забрать код

Вариант А — через git (если код в вашем репозитории):

```bash
sudo mkdir -p /opt/dokuments && sudo chown $USER /opt/dokuments
git clone <адрес-вашего-репозитория> /opt/dokuments
cd /opt/dokuments
```

Вариант Б — просто скопировать папку `dokuments-fixed` на сервер (scp/rsync) в `/opt/dokuments`.

## 2. Настроить и установить

```bash
cd /opt/dokuments
cp deploy/dokuments.env.example .env
nano .env        # впишите свой SECRET_KEY, ALLOWED_HOSTS, DEBUG=False
bash deploy.sh   # создаст venv, поставит зависимости, миграции, статику, спросит логин/пароль админа
```

`deploy.sh` при первом запуске создаёт `.env` и просит его отредактировать — заполните и запустите ещё раз.
Сгенерировать секретный ключ: `python3 -c "import secrets; print(secrets.token_urlsafe(50))"`.

Первый пользователь заводится через `createsuperuser` (саморегистрация отключена по соображениям безопасности). Дальше пользователей и станки заводите в разделе `/admin/`.

## 3. Запустить как службу (переживает перезагрузки)

```bash
sudo cp deploy/dokuments.service /etc/systemd/system/
# при необходимости поправьте User и пути в файле службы
sudo systemctl daemon-reload
sudo systemctl enable --now dokuments
sudo systemctl status dokuments      # проверить, что active (running)
```

После этого приложение доступно на `http://<адрес-сервера>:8000/`.

## 4. (Опционально) nginx на порт 80 / домен / HTTPS

Без nginx всё работает напрямую на порту 8000. Если нужен порт 80, домен или HTTPS:

1. В `deploy/dokuments.service` поменяйте bind на `127.0.0.1:8000`, перезапустите службу.
2. Настройте nginx по образцу `deploy/nginx-dokuments.conf`.
3. Для HTTPS — `sudo apt install certbot python3-certbot-nginx && sudo certbot --nginx`.

## Обновление в будущем

```bash
cd /opt/dokuments && bash update.sh
```

## Бэкапы (обязательно — чертежи в единственном экземпляре)

Ежедневно копируйте базу и файлы на другой носитель. Пример cron:

```bash
# crontab -e
0 2 * * * sqlite3 /opt/dokuments/db.sqlite3 ".backup '/backup/db-$(date +\%F).sqlite3'"
0 2 * * * rsync -a --delete /opt/dokuments/media/ /backup/media/
```

## Частые вопросы

- **Открывается 400 Bad Request** — адрес сервера не вписан в `DJANGO_ALLOWED_HOSTS` в `.env`.
- **Админка без стилей** — не выполнен `collectstatic` (его делает `deploy.sh`/`update.sh`).
- **Не грузится большой файл** — увеличьте `client_max_body_size` в nginx; лимит формы — 100 МБ (меняется в `documents/forms.py`).

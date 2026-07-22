import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Секрет, режим отладки и список хостов читаются из переменных окружения.
# В разработке работают значения по умолчанию, на боевом сервере задайте:
#   DJANGO_SECRET_KEY=<случайная длинная строка>
#   DJANGO_DEBUG=False
#   DJANGO_ALLOWED_HOSTS=docs-server,192.168.1.50   (имя/IP сервера в ЛВС, или *)
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-dev-only-change-me')

DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() in ('1', 'true', 'yes', 'on')

ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# За обратным прокси (nginx) с завершением HTTPS — чтобы Django понимал, что
# соединение защищённое. Влияет на request.scheme (https в QR-кодах) и на CSRF.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Можно явно задать через DJANGO_CSRF_TRUSTED_ORIGINS (нужно, если HTTPS на
# нестандартном порту, напр. https://docs.example:9443). Иначе выводится из хостов.
_csrf_env = os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '').strip()
if _csrf_env:
    CSRF_TRUSTED_ORIGINS = [o.strip() for o in _csrf_env.split(',') if o.strip()]
else:
    CSRF_TRUSTED_ORIGINS = [
        f'https://{h}' for h in ALLOWED_HOSTS
        if h not in ('localhost', '127.0.0.1', '*')
    ]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'documents',  # Наше приложение
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # раздача статики (в т.ч. админки) без nginx
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'doc_explorer.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'documents.context_processors.nav',
            ],
        },
    },
]

WSGI_APPLICATION = 'doc_explorer.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Куда отправлять неавторизованных — на страницу входа.
LOGIN_URL = 'login'

# Единый пароль доступа к базе (для рабочих). Смените через переменную окружения
# SITE_PASSWORD. Управление документами (загрузка/удаление) — в /admin.
SITE_PASSWORD = os.environ.get('SITE_PASSWORD', 'zavod2026')

LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'  # время в списке документов — местное, а не UTC
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'  # нужно для collectstatic и админки в проде

STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedStaticFilesStorage'},
}


MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'


X_FRAME_OPTIONS = 'SAMEORIGIN'

<<<<<<< HEAD
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
LOGIN_URL = '/admin/login/'
=======
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

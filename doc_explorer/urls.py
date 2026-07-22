from django.contrib import admin
from django.urls import path, include
<<<<<<< HEAD
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('documents.urls')), # Подключаем приложение на самый корень сайта
]

# Если у вас настроено добавление медиафайлов для режима разработки:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
=======

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('documents.urls')),
]
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

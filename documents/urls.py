from django.urls import path
from . import views

<<<<<<< HEAD
app_name = 'documents'

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload_document, name='upload_document'),
    path('category/create/', views.create_category, name='create_category'),
    path('document/<int:id>/view/', views.view_document, name='view_document'),
    path('document/<int:id>/delete/', views.delete_document, name='delete_document'),
=======
urlpatterns = [
    path('', views.index, name='index'),
    path('document/add/', views.add_document, name='add_document'),
    path('document/delete/<int:pk>/', views.document_delete, name='document_delete'),
    path('category/add/', views.add_category, name='add_category'),
    path('category/delete/<int:pk>/', views.category_delete, name='category_delete'),
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14
]
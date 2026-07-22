from django.contrib import admin
<<<<<<< HEAD
from .models import Document, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    readonly_fields = ('created_at',)
=======
from .models import Category, Document, Machine


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ['name']
    ordering = ['name']


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ['name', 'inventory_number', 'location']
    search_fields = ['name', 'inventory_number', 'location']
    ordering = ['name']


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'file_type', 'status', 'uploaded_by', 'created_at']
    list_filter = ['status', 'category', 'machines', 'file_type']
    search_fields = ['title']
    date_hierarchy = 'created_at'
    autocomplete_fields = ['category']
    filter_horizontal = ['machines']
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

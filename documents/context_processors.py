<<<<<<< HEAD
# documents/context_processors.py
def nav(request):
    """Context processor для навбара"""
    return {}
=======
from django.db.models import Count
from .models import Category, Machine, Document, KIND_CHOICES


def nav(request):
    """Категории, станки и типы документов для навигации на всех страницах."""
    counts = {
        row['kind']: row['n']
        for row in Document.objects.values('kind').annotate(n=Count('id'))
    }
    kinds = [
        {'key': key, 'label': label, 'count': counts.get(key, 0)}
        for key, label in KIND_CHOICES
        if counts.get(key, 0) > 0
    ]
    return {
        'nav_categories': Category.objects.all(),
        'nav_machines': Machine.objects.all(),
        'nav_kinds': kinds,
    }
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

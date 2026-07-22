from django.shortcuts import render, get_object_or_404, redirect
<<<<<<< HEAD
from django.http import FileResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Document, Category

@login_required
def create_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            Category.objects.get_or_create(name=name.strip())
    return redirect('documents:index')


@login_required
def index(request):
    """Список всех документов с поиском и фильтрацией по категориям"""
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    documents = Document.objects.all()
    
    # Фильтрация по поисковому запросу
    if query:
        documents = documents.filter(title__icontains=query)
        
    # Фильтрация по категории (если передано числовое значение ID)
    if category_id:
        if category_id.isdigit():
            documents = documents.filter(category_id=int(category_id))
            
    # Получаем все категории для выпадающего списка
    categories = Category.objects.all()
    
    context = {
        'documents': documents,
        'categories': categories,
        'q': query,
        'selected_category': category_id,
    }
    return render(request, 'index.html', context)

@login_required
def view_document(request, id):
    """Просмотр документа"""
    doc = get_object_or_404(Document, id=id)
    
    if doc.file:
        return FileResponse(doc.file.open('rb'), content_type='application/pdf')
    
    return redirect('index')

@login_required
@require_POST
def delete_document(request, id):
    """Безопасное удаление документа"""
    doc = Document.objects.filter(id=id).first()
    if doc:
        doc.delete()
    return redirect('documents:index')

@login_required
def upload_document(request):
    """Загрузка нового документа"""
    if request.method == 'POST':
        title = request.POST.get('title')
        file = request.FILES.get('file')
        category_name = request.POST.get('category', 'другое')
        
        if title and file:
            # Превращаем текст категории в объект Category (находим или создаем)
            category_obj, _ = Category.objects.get_or_create(name=category_name.strip())
            
            Document.objects.create(
                title=title,
                file=file,
                category=category_obj
            )
            return redirect('documents:index')
    
=======
from .models import Document, Category

def index(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category')
    
    documents = Document.objects.all()
    if query:
        documents = documents.filter(title__icontains=query)
    if category_id:
        documents = documents.filter(category_id=category_id)
        
    current_category = get_object_or_404(Category, pk=category_id) if category_id else None
    
    return render(request, 'documents/index.html', {
        'documents': documents,
        'current_category': current_category,
        'query': query,
    })

def add_document(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        category_id = request.POST.get('category')
        file = request.FILES.get('file')
        if title and category_id:
            Document.objects.create(title=title, category_id=category_id, file=file)
    return redirect('index')

def document_delete(request, pk):
    document = get_object_or_404(Document, pk=pk)
    if request.method == 'POST':
        document.delete()
    return redirect('index')

def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            Category.objects.create(name=name)
    return redirect('index')

def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14
    return redirect('index')
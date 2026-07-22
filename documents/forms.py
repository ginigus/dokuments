from django import forms
from .models import Document

MAX_UPLOAD_SIZE = 100 * 1024 * 1024  # 100 МБ


class DocumentForm(forms.ModelForm):
    """Загрузка документа: проверяет тип файла (через валидатор модели),
    размер и обязательные поля вместо ручного разбора request.POST."""

    class Meta:
        model = Document
        fields = ['title', 'category', 'file', 'machines']

    def clean_file(self):
        uploaded = self.cleaned_data.get('file')
        if uploaded and uploaded.size > MAX_UPLOAD_SIZE:
            raise forms.ValidationError('Файл слишком большой (максимум 100 МБ).')
        return uploaded

<<<<<<< HEAD
from django.db import models
=======
from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator
from django.db.models.signals import post_delete
from django.dispatch import receiver

# Разрешённые к загрузке форматы. html/svg/js намеренно не допускаются —
# они могли бы выполнить чужой код при открытии по прямой ссылке.
ALLOWED_UPLOAD_EXTENSIONS = [
    # документы и картинки
    'pdf', 'png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp',
    'txt', 'doc', 'docx', 'xls', 'xlsx', 'csv', 'zip', 'rar',
    # чертежи и 3D/CAD/производство
    'dwg', 'dxf', 'stp', 'step', 'igs', 'iges', 'nc', 'cdr', 'eps', 'art', 'scdoc',
]

# Тип документа — второе измерение поверх категорий-моделей
KIND_DRAWING = 'drawing'
KIND_MODEL3D = 'model3d'
KIND_IMAGE = 'image'
KIND_CNC = 'cnc'
KIND_INSTRUCTION = 'instruction'
KIND_TEXTURE = 'texture'
KIND_OTHER = 'other'
KIND_CHOICES = [
    (KIND_DRAWING, 'Чертежи'),
    (KIND_MODEL3D, '3D модели'),
    (KIND_IMAGE, 'Картинки'),
    (KIND_CNC, 'Программы ЧПУ'),
    (KIND_INSTRUCTION, 'Инструкции'),
    (KIND_TEXTURE, 'Текстуры'),
    (KIND_OTHER, 'Прочее'),
]

_IMAGE_EXT = {'jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'}
_MODEL3D_EXT = {'stp', 'step', 'igs', 'iges', 'scdoc'}
_DRAWING_EXT = {'pdf', 'dwg', 'dxf'}
_TEXTURE_EXT = {'cdr', 'eps', 'art'}


def classify_kind(title, file_type):
    """Определяет тип документа по названию и расширению."""
    t = (title or '').lower()
    ext = (file_type or '').lower().lstrip('.')
    if 'инструкц' in t or 'памятк' in t:
        return KIND_INSTRUCTION
    if ext in _IMAGE_EXT:
        return KIND_IMAGE
    if ext in _MODEL3D_EXT:
        return KIND_MODEL3D
    if ext == 'nc':
        return KIND_CNC
    if 'текстур' in t or 'texture' in t:
        return KIND_TEXTURE
    if ext in _DRAWING_EXT:
        return KIND_DRAWING
    if ext in _TEXTURE_EXT:
        return KIND_TEXTURE
    return KIND_OTHER

>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")

<<<<<<< HEAD
=======
    class Meta:
        ordering = ['name']
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14
    def __str__(self):
        return self.name


<<<<<<< HEAD
class Document(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название документа")
    file = models.FileField(upload_to='documents/', verbose_name="Файл")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категория")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")

    def __str__(self):
        return self.title
=======
class Machine(models.Model):
    name = models.CharField(max_length=120, verbose_name="Название/модель")
    inventory_number = models.CharField(max_length=50, blank=True, verbose_name="Инвентарный номер")
    location = models.CharField(max_length=120, blank=True, verbose_name="Участок / цех")

    class Meta:
        ordering = ['name']
        verbose_name = "Станок"
        verbose_name_plural = "Станки"

    def __str__(self):
        if self.inventory_number:
            return f"{self.name} (№{self.inventory_number})"
        return self.name


class Document(models.Model):
    CURRENT = 'current'
    ARCHIVED = 'archived'
    STATUS_CHOICES = [
        (CURRENT, 'Действующий'),
        (ARCHIVED, 'Архив'),
    ]

    title = models.CharField(max_length=255, verbose_name="Название документа")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,  # при удалении категории документы не пропадают
        null=True,
        blank=True,
        verbose_name="Категория",
    )
    file = models.FileField(
        upload_to='uploads/',
        validators=[FileExtensionValidator(allowed_extensions=ALLOWED_UPLOAD_EXTENSIONS)],
        verbose_name="Файл",
    )  # <-- Файлы будут сохраняться в media/uploads/
    file_type = models.CharField(max_length=10, blank=True, verbose_name="Формат")
    kind = models.CharField(
        max_length=20, choices=KIND_CHOICES, blank=True, db_index=True,
        verbose_name="Тип",
    )
    machines = models.ManyToManyField(
        Machine, blank=True, related_name='documents', verbose_name="Станки",
    )
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default=CURRENT,
        verbose_name="Статус",
    )
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        verbose_name="Кто загрузил",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        ordering = ['-created_at']  # новые документы сверху
        verbose_name = "Документ"
        verbose_name_plural = "Документы"

    def save(self, *args, **kwargs):
        if not self.kind:
            self.kind = classify_kind(self.title, self.file_type)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


@receiver(post_delete, sender=Document)
def delete_file_on_document_delete(sender, instance, **kwargs):
    # Django не удаляет сам файл при удалении записи — делаем это вручную,
    # чтобы в media/uploads/ не копились «осиротевшие» файлы.
    if instance.file:
        instance.file.delete(save=False)
>>>>>>> 45adf53f2a72e51489b5e14d205fcec87e22de14

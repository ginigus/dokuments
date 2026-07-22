from django.db import migrations


def backfill_kind(apps, schema_editor):
    Document = apps.get_model('documents', 'Document')
    IMAGE = {'jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'}
    MODEL3D = {'stp', 'step', 'igs', 'iges', 'scdoc'}
    DRAW = {'pdf', 'dwg', 'dxf'}
    TEX = {'cdr', 'eps', 'art'}

    def classify(title, ext):
        t = (title or '').lower()
        ext = (ext or '').lower().lstrip('.')
        if 'инструкц' in t or 'памятк' in t:
            return 'instruction'
        if ext in IMAGE:
            return 'image'
        if ext in MODEL3D:
            return 'model3d'
        if ext == 'nc':
            return 'cnc'
        if 'текстур' in t or 'texture' in t:
            return 'texture'
        if ext in DRAW:
            return 'drawing'
        if ext in TEX:
            return 'texture'
        return 'other'

    for doc in Document.objects.all().iterator():
        k = classify(doc.title, doc.file_type)
        if doc.kind != k:
            doc.kind = k
            doc.save(update_fields=['kind'])


class Migration(migrations.Migration):

    dependencies = [
        ('documents', '0006_document_kind'),
    ]

    operations = [
        migrations.RunPython(backfill_kind, migrations.RunPython.noop),
    ]

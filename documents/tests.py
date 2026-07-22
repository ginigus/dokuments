from django.test import TestCase, override_settings
from django.urls import reverse, NoReverseMatch
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Category, Document, Machine


def authorize(client):
    """Помечает сессию как прошедшую пароль-гейт."""
    session = client.session
    session['authorized'] = True
    session.save()


@override_settings(SITE_PASSWORD='secret123')
class LoginTests(TestCase):
    def test_login_page_is_public(self):
        resp = self.client.get(reverse('login'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Введите пароль')

    def test_wrong_password_rejected(self):
        resp = self.client.post(reverse('login'), {'password': 'nope'})
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(self.client.session.get('authorized'))

    def test_correct_password_grants_access(self):
        resp = self.client.post(reverse('login'), {'password': 'secret123'})
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(self.client.session.get('authorized'))
        # и теперь главная открывается
        self.assertEqual(self.client.get(reverse('index')).status_code, 200)

    def test_logout_clears_access(self):
        authorize(self.client)
        self.client.post(reverse('logout'))
        self.assertFalse(self.client.session.get('authorized'))


class AccessControlTests(TestCase):
    def setUp(self):
        self.machine = Machine.objects.create(name='16К20')
        self.doc = Document.objects.create(
            title='секретный чертёж',
            file=SimpleUploadedFile('secret.pdf', b'%PDF'), file_type='pdf',
        )

    def test_index_requires_password(self):
        resp = self.client.get(reverse('index'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/login/', resp['Location'])

    def test_machine_requires_password(self):
        resp = self.client.get(reverse('machine_detail', args=[self.machine.id]))
        self.assertEqual(resp.status_code, 302)

    def test_media_requires_password(self):
        resp = self.client.get(self.doc.file.url)
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/login/', resp['Location'])

    def test_authorized_sees_everything(self):
        authorize(self.client)
        self.assertEqual(self.client.get(reverse('index')).status_code, 200)
        self.assertEqual(self.client.get(reverse('machine_detail', args=[self.machine.id])).status_code, 200)
        self.assertEqual(self.client.get(self.doc.file.url).status_code, 200)


class DeleteRemovedTests(TestCase):
    def test_delete_route_is_gone(self):
        with self.assertRaises(NoReverseMatch):
            reverse('delete_document', args=[1])


class UploadTests(TestCase):
    def setUp(self):
        authorize(self.client)
        self.cat = Category.objects.create(name='Инструкции')

    def test_dangerous_html_rejected(self):
        self.client.post(reverse('add_document'), {
            'title': 'вредный', 'category': self.cat.id,
            'file': SimpleUploadedFile('evil.html', b'<script>alert(1)</script>'),
        })
        self.assertEqual(Document.objects.count(), 0)

    def test_pdf_accepted_and_type_saved(self):
        self.client.post(reverse('add_document'), {
            'title': 'Паспорт', 'category': self.cat.id,
            'file': SimpleUploadedFile('p.pdf', b'%PDF'),
        })
        self.assertEqual(Document.objects.count(), 1)
        self.assertEqual(Document.objects.first().file_type, 'pdf')

    def test_missing_file_no_crash(self):
        self.client.post(reverse('add_document'), {'title': 'без файла', 'category': self.cat.id})
        self.assertEqual(Document.objects.count(), 0)

    def test_upload_attaches_machines(self):
        m = Machine.objects.create(name='2Н135')
        self.client.post(reverse('add_document'), {
            'title': 'Схема', 'category': self.cat.id, 'machines': [m.id],
            'file': SimpleUploadedFile('s.pdf', b'%PDF'),
        })
        self.assertIn(m, Document.objects.get(title='Схема').machines.all())


class IndexRobustnessTests(TestCase):
    def setUp(self):
        authorize(self.client)
        self.cat = Category.objects.create(name='Чертежи')
        Document.objects.create(title='Вал приводной', category=self.cat,
                                file=SimpleUploadedFile('v.pdf', b'%PDF'), file_type='pdf')
        Document.objects.create(title='Схема электрическая', category=self.cat,
                                file=SimpleUploadedFile('s.pdf', b'%PDF'), file_type='pdf')

    def test_bad_category_param_no_crash(self):
        self.assertEqual(self.client.get(reverse('index'), {'category': 'abc'}).status_code, 200)

    def test_search_cyrillic_case_insensitive(self):
        resp = self.client.get(reverse('index'), {'q': 'вал'})
        self.assertContains(resp, 'Вал приводной')
        self.assertNotContains(resp, 'Схема электрическая')


class MachineTests(TestCase):
    def setUp(self):
        authorize(self.client)
        self.machine = Machine.objects.create(name='16К20', inventory_number='42')
        self.doc = Document.objects.create(
            title='Паспорт 16К20',
            file=SimpleUploadedFile('p.pdf', b'%PDF'), file_type='pdf')
        self.doc.machines.add(self.machine)

    def test_machine_page_shows_docs(self):
        resp = self.client.get(reverse('machine_detail', args=[self.machine.id]))
        self.assertContains(resp, 'Паспорт 16К20')
        self.assertContains(resp, '16К20')

    def test_qr_returns_svg(self):
        resp = self.client.get(reverse('machine_qr', args=[self.machine.id]))
        self.assertEqual(resp['Content-Type'], 'image/svg+xml')
        self.assertIn(b'<svg', resp.content)


class KindTests(TestCase):
    def setUp(self):
        authorize(self.client)
        self.cat = Category.objects.create(name='Альба')

    def mk(self, title, ext):
        return Document.objects.create(
            title=title, category=self.cat,
            file=SimpleUploadedFile('f.' + ext, b'%PDF'), file_type=ext)

    def test_auto_classification(self):
        self.assertEqual(self.mk('Деталь плоская', 'pdf').kind, 'drawing')
        self.assertEqual(self.mk('Корпус объёмный', 'step').kind, 'model3d')
        self.assertEqual(self.mk('Фото детали', 'jpg').kind, 'image')
        self.assertEqual(self.mk('Управляющая программа', 'nc').kind, 'cnc')
        self.assertEqual(self.mk('Инструкция по сборке', 'pdf').kind, 'instruction')
        self.assertEqual(self.mk('Текстура дерева', 'eps').kind, 'texture')

    def test_kind_filter(self):
        self.mk('Деталь плоская', 'pdf')      # drawing
        self.mk('Корпус объёмный', 'step')    # model3d
        resp = self.client.get(reverse('index'), {'kind': 'model3d'})
        self.assertContains(resp, 'Корпус объёмный')
        self.assertNotContains(resp, 'Деталь плоская')


class CategoryCascadeTests(TestCase):
    def test_deleting_category_keeps_documents(self):
        cat = Category.objects.create(name='Временная')
        doc = Document.objects.create(title='чертёж', category=cat,
                                      file=SimpleUploadedFile('d.pdf', b'%PDF'), file_type='pdf')
        cat.delete()
        doc.refresh_from_db()
        self.assertIsNone(doc.category)
        self.assertTrue(Document.objects.filter(id=doc.id).exists())

    def test_deleting_document_removes_file(self):
        import os
        doc = Document.objects.create(title='x', file=SimpleUploadedFile('x.pdf', b'%PDF'), file_type='pdf')
        path = doc.file.path
        self.assertTrue(os.path.exists(path))
        doc.delete()
        self.assertFalse(os.path.exists(path))

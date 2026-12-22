from html.parser import HTMLParser

from django.contrib.auth import get_user_model
from django.contrib.sessions.models import Session
from django.contrib.staticfiles import finders
from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.extend(value for name, value in attrs if name == 'href')


class HomePageTests(SimpleTestCase):
    def test_home_page_renders_shared_layout(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/home.html')
        self.assertTemplateUsed(response, 'base.html')
        self.assertContains(response, 'Train with purpose.')
        self.assertContains(response, reverse('login'))
        self.assertNotContains(response, reverse('admin:index'))

    def test_home_page_has_platform_and_role_sections(self):
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, 'id="platform"')
        self.assertContains(response, 'id="roles"')

    def test_home_links_and_assets_exist(self):
        response = self.client.get(reverse('core:home'))
        parser = PageLinks()
        parser.feed(response.content.decode())
        self.assertTrue(parser.links)
        for link in parser.links:
            with self.subTest(link=link):
                if '#' in link:
                    fragment = link.split('#', 1)[1]
                    self.assertContains(response, f'id="{fragment}"')
                if link.startswith('/'):
                    self.assertIn(link.split('#', 1)[0], [reverse('core:home'), reverse('login')])
        for asset in ('css/style.css', 'js/main.js', 'images/training-track.svg', 'images/favicon.svg'):
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))


class AdminAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.staff = user_model.objects.create_superuser('test_admin', 'admin@example.com', 'test-password-123')
        cls.member = user_model.objects.create_user('test_member', password='test-password-123')
        cls.limited_staff = user_model.objects.create_user('limited_staff', password='test-password-123', is_staff=True)

    def test_anonymous_admin_access_redirects_to_login(self):
        response = self.client.get(reverse('admin:index'))
        self.assertRedirects(response, f"{reverse('admin:login')}?next={reverse('admin:index')}")

    def test_missing_and_invalid_credentials_are_rejected(self):
        for data in ({}, {'username': 'test_admin', 'password': 'wrong-password'}):
            with self.subTest(data=data):
                response = self.client.post(reverse('admin:login'), data)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context['form'].errors)
                self.assertNotIn('_auth_user_id', self.client.session)

    def test_nonstaff_user_cannot_access_admin(self):
        self.client.force_login(self.member)
        response = self.client.get(reverse('admin:index'))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse('admin:login')))

    def test_nonstaff_credentials_are_rejected_at_admin_login(self):
        response = self.client.post(reverse('admin:login'), {'username': 'test_member', 'password': 'test-password-123'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_staff_without_permissions_cannot_manage_users(self):
        self.client.force_login(self.limited_staff)
        response = self.client.get(reverse('admin:auth_user_changelist'))
        self.assertEqual(response.status_code, 403)

    def test_staff_can_sign_in_and_access_admin(self):
        response = self.client.post(reverse('admin:login'), {'username': 'test_admin', 'password': 'test-password-123'})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Session.objects.filter(session_key=self.client.session.session_key).exists())
        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 200)

    def test_login_post_requires_csrf(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(reverse('admin:login'), {'username': 'test_admin', 'password': 'test-password-123'})
        self.assertEqual(response.status_code, 403)

    def test_public_login_page_and_invalid_submission(self):
        response = self.client.get(reverse('login'))
        self.assertContains(response, 'Account access')
        for data in ({}, {'username': 'test_member', 'password': 'wrong-password'}):
            with self.subTest(data=data):
                response = self.client.post(reverse('login'), data)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context['form'].errors)
                self.assertNotIn('_auth_user_id', self.client.session)

    def test_member_login_and_logout(self):
        response = self.client.post(reverse('login'), {'username': 'test_member', 'password': 'test-password-123'})
        self.assertRedirects(response, reverse('core:home'))
        home = self.client.get(reverse('core:home'))
        self.assertContains(home, 'Log out')
        self.assertNotContains(home, reverse('admin:index'))
        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 302)
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)
        self.assertRedirects(self.client.post(reverse('logout')), reverse('core:home'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_admin_link_is_only_visible_to_staff(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, reverse('admin:index'))

    def test_public_login_requires_csrf_and_rejects_external_redirect(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post(reverse('login'), {}).status_code, 403)
        response = self.client.post(
            reverse('login'),
            {'username': 'test_member', 'password': 'test-password-123', 'next': 'https://example.com/'},
        )
        self.assertRedirects(response, reverse('core:home'))

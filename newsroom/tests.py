from datetime import date

from django.test import TestCase
from django.urls import reverse

from newsroom.forms import NewspaperForm
from newsroom.models import Newspaper, Redactor, Topic


class NewsroomTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.topic = Topic.objects.create(name="Business")
        cls.redactor = Redactor.objects.create_user(
            username="editor",
            password="test-password-123",
            first_name="Jane",
            last_name="Doe",
            years_of_experience=5,
        )
        cls.newspaper = Newspaper.objects.create(
            title="Bitcoin Falls to the Bottom!",
            content="Test newspaper content.",
            published_date=date(2026, 7, 15),
            topic=cls.topic,
        )
        cls.newspaper.publishers.add(cls.redactor)


class ModelTests(NewsroomTestCase):
    def test_topic_string_representation(self):
        self.assertEqual(str(self.topic), "Business")

    def test_redactor_string_representation(self):
        self.assertEqual(str(self.redactor), "editor (Jane Doe)")

    def test_newspaper_string_representation(self):
        self.assertEqual(str(self.newspaper), "Bitcoin Falls to the Bottom!")

    def test_newspaper_relationships(self):
        self.assertEqual(self.newspaper.topic, self.topic)
        self.assertIn(self.redactor, self.newspaper.publishers.all())
        self.assertIn(self.newspaper, self.redactor.newspapers.all())

    def test_absolute_urls(self):
        self.assertEqual(
            self.newspaper.get_absolute_url(),
            reverse("newsroom:newspaper-detail", args=[self.newspaper.pk]),
        )
        self.assertEqual(
            self.redactor.get_absolute_url(),
            reverse("newsroom:redactor-detail", args=[self.redactor.pk]),
        )


class NewspaperFormTests(NewsroomTestCase):
    def test_valid_newspaper_form(self):
        form = NewspaperForm(
            data={
                "title": "Weather Forecast",
                "content": "Sunny weather is expected.",
                "published_date": "2026-07-16",
                "topic": self.topic.pk,
                "publishers": [self.redactor.pk],
            }
        )

        self.assertTrue(form.is_valid())


class PublicViewTests(NewsroomTestCase):
    def test_public_pages_are_available(self):
        urls = (
            reverse("newsroom:index"),
            reverse("newsroom:newspaper-list"),
            reverse("newsroom:newspaper-detail", args=[self.newspaper.pk]),
            reverse("newsroom:topic-list"),
            reverse("newsroom:topic-detail", args=[self.topic.pk]),
            reverse("newsroom:redactor-list"),
            reverse("newsroom:redactor-detail", args=[self.redactor.pk]),
            reverse("login"),
        )

        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_newspaper_search(self):
        response = self.client.get(
            reverse("newsroom:newspaper-list"),
            {"title": "Bitcoin"},
        )

        self.assertContains(response, self.newspaper.title)

    def test_redactor_search(self):
        response = self.client.get(
            reverse("newsroom:redactor-list"),
            {"username": "editor"},
        )

        self.assertContains(response, self.redactor.username)


class ProtectedViewTests(NewsroomTestCase):
    def test_create_pages_require_login(self):
        urls = (
            reverse("newsroom:newspaper-create"),
            reverse("newsroom:topic-create"),
            reverse("newsroom:redactor-create"),
        )

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 302)
                self.assertIn(reverse("login"), response.url)

    def test_authenticated_redactor_can_open_crud_pages(self):
        self.client.force_login(self.redactor)
        urls = (
            reverse("newsroom:newspaper-create"),
            reverse("newsroom:newspaper-update", args=[self.newspaper.pk]),
            reverse("newsroom:newspaper-delete", args=[self.newspaper.pk]),
            reverse("newsroom:topic-create"),
            reverse("newsroom:topic-update", args=[self.topic.pk]),
            reverse("newsroom:topic-delete", args=[self.topic.pk]),
            reverse("newsroom:redactor-create"),
            reverse("newsroom:redactor-update", args=[self.redactor.pk]),
            reverse("newsroom:redactor-delete", args=[self.redactor.pk]),
        )

        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Group

class HomePageTests(TestCase):

    def test_homepage_loads_successfully(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "library/home.html")
        self.assertTemplateUsed(response, "library/base.html")

class MemberPermissionTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.member_group = Group.objects.get(name="Member")

        cls.member = User.objects.create_user(
            username="test_member",
            password="testpassword123"
        )

        cls.member.groups.add(cls.member_group)

    def test_member_can_view_catalogue(self):
        models = ["book", "author", "category", "publisher"]

        for model in models:
            with self.subTest(model=model):
                self.assertTrue(
                    self.member.has_perm(f"library.view_{model}")
                )

    def test_member_cannot_manage_catalogue(self):
        models = ["book", "author", "category", "publisher"]

        for model in models:
            for action in ["add", "change", "delete"]:
                with self.subTest(model=model, action=action):
                    self.assertFalse(
                        self.member.has_perm(
                            f"library.{action}_{model}"
                        )
                    )

    def test_member_belongs_to_member_group(self):
        self.assertTrue(
            self.member.groups.filter(name="Member").exists()
        )


class LibrarianPermissionTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.librarian_group = Group.objects.get(name="Librarian")

        cls.librarian = User.objects.create_user(
            username="test_librarian",
            password="testpassword123"
        )

        cls.librarian.groups.add(cls.librarian_group)

    def test_librarian_can_manage_catalogue(self):
        models = ["book", "author", "category", "publisher"]

        for model in models:
            for action in ["add", "change", "delete", "view"]:
                with self.subTest(model=model, action=action):
                    self.assertTrue(
                        self.librarian.has_perm(
                            f"library.{action}_{model}"
                        )
                    )

    def test_librarian_belongs_to_librarian_group(self):
        self.assertTrue(
            self.librarian.groups.filter(name="Librarian").exists()
        )

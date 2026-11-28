from django.test import TestCase
from django.contrib.auth import get_user_model


User = get_user_model()


class UserModelTests(TestCase):

    def test_create_user(self):
        user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="StrongTestPassword123!",
        )

        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.check_password("StrongTestPassword123!"))
        self.assertFalse(user.check_password("WrongPassword123!"))


class UserAuthenticationTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="StrongTestPassword123!",
        )

    def test_login_with_correct_password(self):
        result = self.client.login(
            username="testuser",
            password="StrongTestPassword123!",
        )

        self.assertTrue(result)

    def test_login_with_incorrect_password(self):
        result = self.client.login(
            username="testuser",
            password="WrongPassword123!",
        )

        self.assertFalse(result)

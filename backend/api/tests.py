from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase
from rest_framework.test import APIRequestFactory

from . import views


class AuthenticationApiUnitTests(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()

    @patch("api.views.User.objects.get")
    def test_check_user_returns_true_for_registered_email(self, get_user):
        get_user.return_value = SimpleNamespace(email="student@example.com")
        request = self.factory.post(
            "/api/checkuser/", {"email": "student@example.com"}, format="json"
        )

        response = views.checkUserView.as_view()(request)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["success"])
        self.assertTrue(response.data["exists"])
        get_user.assert_called_once_with(email="student@example.com")

    @patch("api.views.RefreshToken.for_user")
    @patch("api.views.check_password", return_value=True)
    @patch("api.views.User.objects.get")
    def test_login_returns_access_token_for_valid_credentials(
        self, get_user, _check_password, for_user
    ):
        get_user.return_value = SimpleNamespace(password="hashed-password")
        for_user.return_value = SimpleNamespace(
            access_token="test-access-token"
        )
        request = self.factory.post(
            "/api/login/",
            {"email": "student@example.com", "password": "valid-password"},
            format="json",
        )

        response = views.LoginView.as_view()(request)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["success"])
        self.assertEqual(response.data["access_token"], "test-access-token")
        get_user.assert_called_once_with(email="student@example.com")

    def test_posts_endpoint_requires_authentication(self):
        request = self.factory.get("/api/posts/")

        response = views.PostsListAPIView.as_view()(request)

        self.assertEqual(response.status_code, 401)

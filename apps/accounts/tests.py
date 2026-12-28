import pytest

from apps.accounts.models import User

pytestmark = pytest.mark.django_db


def test_new_user_is_a_viewer():
    user = User.objects.create_user(username="ada", password="Str0ng-pass-123")
    assert user.role == User.Role.VIEWER


def test_superuser_is_an_administrator():
    user = User.objects.create_superuser(username="root", password="Str0ng-pass-123")
    assert user.role == User.Role.ADMINISTRATOR


def test_password_is_not_stored_as_plain_text():
    user = User.objects.create_user(username="ben", password="Str0ng-pass-123")
    assert user.password != "Str0ng-pass-123"
    assert user.check_password("Str0ng-pass-123")

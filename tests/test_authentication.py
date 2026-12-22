
import json

import pytest

from auth.authentication import Auth
from exceptions.exceptions import (
    InvalidPasswordError,
    NoPasswordSetError,
    PasswordAlreadySetError,
    PasswordTooShortError,
)


@pytest.fixture
def auth(tmp_path):
    return Auth(tmp_path / "auth.json")


def test_has_password_initially_false(auth):
    assert not auth.has_password()


def test_set_password(auth):
    auth.set_password("TestPassword123")

    assert auth.has_password()


def test_set_password_twice(auth):
    auth.set_password("TestPassword123")

    with pytest.raises(PasswordAlreadySetError):
        auth.set_password("AnotherPassword123")


def test_empty_password(auth):
    with pytest.raises(InvalidPasswordError):
        auth.set_password("")


def test_short_password(auth):
    with pytest.raises(PasswordTooShortError):
        auth.set_password("short")


def test_password_exactly_8_characters(auth):
    auth.set_password("12345678")

    assert auth.has_password()
    assert auth.verify_password("12345678")


def test_verify_correct_password(auth):
    password = "TestPassword123"

    auth.set_password(password)

    assert auth.verify_password(password) is True


def test_verify_wrong_password(auth):
    auth.set_password("TestPassword123")

    with pytest.raises(InvalidPasswordError):
        auth.verify_password("WrongPassword123")


def test_verify_without_password(auth):
    with pytest.raises(NoPasswordSetError):
        auth.verify_password("TestPassword123")


def test_change_password(auth):
    old_password = "OldPassword123"
    new_password = "NewPassword123"

    auth.set_password(old_password)
    auth.change_password(old_password, new_password)

    assert auth.verify_password(new_password) is True


def test_old_password_no_longer_works_after_change(auth):
    old_password = "OldPassword123"
    new_password = "NewPassword123"

    auth.set_password(old_password)
    auth.change_password(old_password, new_password)

    with pytest.raises(InvalidPasswordError):
        auth.verify_password(old_password)


def test_change_password_with_wrong_current_password(auth):
    auth.set_password("OldPassword123")

    with pytest.raises(InvalidPasswordError):
        auth.change_password(
            "WrongPassword123",
            "NewPassword123",
        )


def test_change_password_with_short_new_password(auth):
    auth.set_password("OldPassword123")

    with pytest.raises(PasswordTooShortError):
        auth.change_password(
            "OldPassword123",
            "short",
        )


def test_remove_password(auth):
    password = "TestPassword123"

    auth.set_password(password)
    auth.remove_password(password)

    assert not auth.has_password()


def test_remove_password_with_wrong_password(auth):
    auth.set_password("TestPassword123")

    with pytest.raises(InvalidPasswordError):
        auth.remove_password("WrongPassword123")

    assert auth.has_password()


def test_remove_password_without_password(auth):
    with pytest.raises(NoPasswordSetError):
        auth.remove_password("TestPassword123")


def test_password_is_not_stored_as_plaintext(auth):
    password = "SuperSecretPassword123"

    auth.set_password(password)

    with open(auth.file_path, "r", encoding="utf-8") as file:
        auth_data = json.load(file)

    assert "salt" in auth_data
    assert "password_hash" in auth_data

    assert password not in json.dumps(auth_data)


def test_password_hash_and_salt_are_hex_strings(auth):
    auth.set_password("TestPassword123")

    with open(auth.file_path, "r", encoding="utf-8") as file:
        auth_data = json.load(file)

    assert isinstance(auth_data["salt"], str)
    assert isinstance(auth_data["password_hash"], str)

    int(auth_data["salt"], 16)
    int(auth_data["password_hash"], 16)


def test_password_file_is_created_in_parent_directory(tmp_path):
    auth_file = tmp_path / "nested" / "folder" / "auth.json"
    auth = Auth(auth_file)

    auth.set_password("TestPassword123")

    assert auth_file.exists()


def test_remove_password_deletes_file(auth):
    password = "TestPassword123"

    auth.set_password(password)

    auth.remove_password(password)

    assert not auth.file_path.exists() if hasattr(auth.file_path, "exists") else not auth.has_password()

import hashlib
import hmac
import json
import secrets
from pathlib import Path

from exceptions.exceptions import (
    InvalidPasswordError,
    NoPasswordSetError,
    PasswordAlreadySetError,
    PasswordTooShortError,
)

AUTH_FILE = "storage/auth.json"
ITERATIONS = 600_000


class Auth:
    def __init__(self, file_path=AUTH_FILE):
        self.file_path = file_path

    def _hash_password(self, password, salt):
        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt,
            ITERATIONS
        )
        return password_hash

    def _validate_password(self, password):
        if not password:
            raise InvalidPasswordError(
                "Password cannot be empty."
            )

        if len(password) < 8:
            raise PasswordTooShortError(
                "Password must be at least 8 characters long."
            )

    def set_password(self, password):
        self._validate_password(password)

        if self.has_password():
            raise PasswordAlreadySetError(
                "A password has already been set."
            )

        salt = secrets.token_bytes(16)
        password_hash = self._hash_password(password, salt)

        auth_data = {
            "salt": salt.hex(),
            "password_hash": password_hash.hex()
        }

        path = Path(self.file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w") as file:
            json.dump(auth_data, file, indent=4)

    def has_password(self):
        return Path(self.file_path).exists()

    def verify_password(self, password):
        if not self.has_password():
            raise NoPasswordSetError(
                "No password has been set."
            )

        path = Path(self.file_path)

        with open(path, "r") as file:
            auth_data = json.load(file)

        salt = bytes.fromhex(auth_data["salt"])
        stored_hash = bytes.fromhex(auth_data["password_hash"])

        password_hash = self._hash_password(password, salt)

        if not hmac.compare_digest(password_hash, stored_hash):
            raise InvalidPasswordError(
                "Incorrect password."
            )

        return True

    def change_password(self, current_password, new_password):
        self._validate_password(new_password)

        self.verify_password(current_password)

        path = Path(self.file_path)

        salt = secrets.token_bytes(16)
        password_hash = self._hash_password(new_password, salt)

        auth_data = {
            "salt": salt.hex(),
            "password_hash": password_hash.hex()
        }

        with open(path, "w") as file:
            json.dump(auth_data, file, indent=4)

    def remove_password(self, current_password):
        self.verify_password(current_password)

        path = Path(self.file_path)
        path.unlink()


def tests():
    test_auth = Auth("storage/test_auth.json")

    password = "TestPassword123"
    new_password = "NewPassword123"

    # Test password creation
    test_auth.set_password(password)

    assert test_auth.has_password()

    # Test correct password
    assert test_auth.verify_password(password)

    # Test incorrect password
    try:
        test_auth.verify_password("WrongPassword")
        assert False
    except InvalidPasswordError:
        pass

    # Test setting a password when one already exists
    try:
        test_auth.set_password("AnotherPassword123")
        assert False
    except PasswordAlreadySetError:
        pass

    # Test changing password with wrong current password
    try:
        test_auth.change_password(
            "WrongPassword",
            new_password
        )
        assert False
    except InvalidPasswordError:
        pass

    # Test changing password
    test_auth.change_password(
        password,
        new_password
    )

    assert test_auth.verify_password(new_password)

    # Old password should no longer work
    try:
        test_auth.verify_password(password)
        assert False
    except InvalidPasswordError:
        pass

    # Test empty password
    try:
        test_auth.set_password("")
        assert False
    except InvalidPasswordError:
        pass

    # Test short password
    try:
        test_auth.set_password("short")
        assert False
    except PasswordTooShortError:
        pass

    # Test removing password with wrong password
    try:
        test_auth.remove_password("WrongPassword")
        assert False
    except InvalidPasswordError:
        pass

    # Test removing password
    test_auth.remove_password(new_password)

    assert not test_auth.has_password()

    # Test verifying when no password exists
    try:
        test_auth.verify_password(new_password)
        assert False
    except NoPasswordSetError:
        pass

    print("All authentication tests passed.")


if __name__ == "__main__":
    tests()
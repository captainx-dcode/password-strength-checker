
import unittest

from final_password_test import (
    check_length,
    check_case,
    check_digits_special,
    check_common_passwords,
    check_password_strength
)


class TestPasswordChecker(unittest.TestCase):

    # Test password length
    def test_password_length_valid(self):
        result, message = check_length("SecurePass123!")
        self.assertTrue(result)

    def test_password_length_invalid(self):
        result, message = check_length("Short1!")
        self.assertFalse(result)

    # Test uppercase and lowercase characters
    def test_password_case_valid(self):
        result, message = check_case("SecurePassword")
        self.assertTrue(result)

    def test_password_case_invalid(self):
        result, message = check_case("securepassword")
        self.assertFalse(result)

    # Test digits and special characters
    def test_digits_special_valid(self):
        result, message = check_digits_special("SecurePass123!")
        self.assertTrue(result)

    def test_digits_missing(self):
        result, message = check_digits_special("SecurePassword!")
        self.assertFalse(result)

    def test_special_character_missing(self):
        result, message = check_digits_special("SecurePass123")
        self.assertFalse(result)

    # Test common password detection
    def test_common_password_detected(self):
        result, message = check_common_passwords("password")
        self.assertFalse(result)

    def test_common_password_case_insensitive(self):
        result, message = check_common_passwords("PASSWORD")
        self.assertFalse(result)

    def test_unique_password_accepted(self):
        result, message = check_common_passwords("SecurePass123!")
        self.assertTrue(result)

    # Test overall password assessment
    def test_strong_password(self):
        result, message = check_password_strength("SecurePass123!")
        self.assertTrue(result)
        self.assertIn("Strong Password", message)

    def test_weak_password(self):
        result, message = check_password_strength("short")
        self.assertFalse(result)
        self.assertIn("Weak Password", message)

    def test_multiple_failed_requirements(self):
        result, message = check_password_strength("short")
        self.assertFalse(result)
        self.assertIn("12 characters", message)
        self.assertIn("uppercase and lowercase", message)


if __name__ == "__main__":
    unittest.main()

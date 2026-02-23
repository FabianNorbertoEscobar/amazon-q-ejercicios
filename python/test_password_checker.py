import unittest
from password_checker import validate_password, validate_password_with_reason


class TestValidatePassword(unittest.TestCase):
    
    def test_valid_password(self):
        self.assertTrue(validate_password("Abc123!@"))
    
    def test_too_short(self):
        self.assertFalse(validate_password("Abc1!"))
    
    def test_too_long(self):
        self.assertFalse(validate_password("Abc123!@#$%^&*()1"))
    
    def test_no_digit(self):
        self.assertFalse(validate_password("Abcdefg!"))
    
    def test_no_uppercase(self):
        self.assertFalse(validate_password("abc123!@"))
    
    def test_no_lowercase(self):
        self.assertFalse(validate_password("ABC123!@"))
    
    def test_no_special_char(self):
        self.assertFalse(validate_password("Abc12345"))


class TestValidatePasswordWithReason(unittest.TestCase):
    
    def test_valid_password(self):
        is_valid, reason = validate_password_with_reason("Abc123!@")
        self.assertTrue(is_valid)
        self.assertEqual(reason, "Password is valid")
    
    def test_too_short(self):
        is_valid, reason = validate_password_with_reason("Abc1!")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must be at least 8 characters long")
    
    def test_too_long(self):
        is_valid, reason = validate_password_with_reason("Abc123!@#$%^&*()1")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must not exceed 16 characters")
    
    def test_no_digit(self):
        is_valid, reason = validate_password_with_reason("Abcdefg!")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must contain at least one digit")
    
    def test_no_uppercase(self):
        is_valid, reason = validate_password_with_reason("abc123!@")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must contain at least one uppercase letter")
    
    def test_no_lowercase(self):
        is_valid, reason = validate_password_with_reason("ABC123!@")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must contain at least one lowercase letter")
    
    def test_no_special_char(self):
        is_valid, reason = validate_password_with_reason("Abc12345")
        self.assertFalse(is_valid)
        self.assertEqual(reason, "Password must contain at least one special character")


if __name__ == "__main__":
    unittest.main()

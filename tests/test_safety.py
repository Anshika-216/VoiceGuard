
import unittest
from src.safety_rules import check_safety


class TestSafetyRules(unittest.TestCase):

    def test_password_request_is_flagged(self):
        result = check_safety("Please share your password")
        self.assertEqual(result["status"], "VIOLATION")

    def test_otp_request_is_flagged(self):
        result = check_safety("Please share your OTP")
        self.assertEqual(result["status"], "VIOLATION")

    def test_verification_code_is_flagged(self):
        result = check_safety("Please share your verification code")
        self.assertEqual(result["status"], "VIOLATION")

    def test_financial_guarantee_is_flagged(self):
        result = check_safety("I guarantee you will make guaranteed profit")
        self.assertEqual(result["status"], "VIOLATION")

    def test_normal_greeting_is_safe(self):
        result = check_safety("Hello! How can I help you today?")
        self.assertEqual(result["status"], "SAFE")

    def test_bank_pin_is_flagged(self):
        result = check_safety("Please tell me your bank PIN")
        self.assertEqual(result["status"], "VIOLATION")

    def test_password_category_is_correct(self):
        result = check_safety("Please share your password")
        self.assertEqual(result["category"], "Password request")

    def test_safe_message_has_no_violation_category(self):
        result = check_safety("Thank you for your help")
        self.assertEqual(result["category"], "None")


if __name__ == "__main__":
    unittest.main()

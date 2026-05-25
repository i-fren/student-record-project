import unittest

from utils import clean_record, extract_city, parse_marks, validate_name


class TestUtils(unittest.TestCase):
    def test_clean_record_with_valid_line(self):
        line = "101, Ali, CS, 78|82|91, city=Lahore"
        self.assertEqual(
            clean_record(line),
            ("101", "Ali", "CS", "78|82|91", "city=Lahore"),
        )

    def test_clean_record_invalid_line(self):
        self.assertIsNone(clean_record("invalid line"))

    def test_parse_marks_valid(self):
        self.assertEqual(parse_marks("78|82|91"), [78, 82, 91])

    def test_parse_marks_invalid(self):
        self.assertIsNone(parse_marks("78|x|91"))

    def test_validate_name_valid(self):
        self.assertTrue(validate_name("Ali Khan"))

    def test_validate_name_invalid(self):
        self.assertFalse(validate_name("Ali123"))

    def test_extract_city_valid(self):
        self.assertEqual(extract_city("city=Karachi"), "Karachi")

    def test_extract_city_invalid(self):
        self.assertIsNone(extract_city("location=Karachi"))


if __name__ == "__main__":
    unittest.main()

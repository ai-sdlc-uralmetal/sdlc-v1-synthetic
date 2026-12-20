import unittest

from src.parser import ValidationError, WorkRequest, parse


class InputType(unittest.TestCase):
    def test_non_strings_raise_validation_error(self):
        for value in (None, 42, b"Task: tidy shelf", ["Task: tidy shelf"]):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                parse(value)

    def test_string_subclass_preserves_contract(self):
        class Text(str):
            pass

        self.assertEqual(
            parse(Text("Task: tidy shelf\nPriority: 2\nEstimate: 15")),
            WorkRequest("tidy shelf", 2, 15),
        )

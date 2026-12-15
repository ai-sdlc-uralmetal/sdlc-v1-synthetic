import unittest

from src.parser import ValidationError, WorkRequest, parse


class PublicContractSmoke(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(
            parse("Priority: 2\nEstimate: 15\nTask: tidy shelf"),
            WorkRequest("tidy shelf", 2, 15),
        )

    def test_missing_field(self):
        with self.assertRaises(ValidationError):
            parse("Task: tidy shelf\nPriority: 2")

    def test_out_of_range(self):
        with self.assertRaises(ValidationError):
            parse("Task: tidy shelf\nPriority: 0\nEstimate: 15")


if __name__ == "__main__":
    unittest.main()

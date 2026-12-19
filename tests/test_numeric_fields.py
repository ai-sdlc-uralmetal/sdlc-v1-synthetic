import unittest

from src.parser import ValidationError, WorkRequest, parse


class NumericFields(unittest.TestCase):
    def test_priority_rejects_non_decimal(self):
        for value in ("urgent", "+2", "٢"):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                parse(f"Task: Fold paper\nPriority: {value}\nEstimate: 30")

    def test_estimate_rejects_non_decimal_or_oversized_input(self):
        for value in ("half", "2.5", "9" * 5000):
            with self.subTest(size=len(value)), self.assertRaises(ValidationError):
                parse(f"Task: Fold paper\nPriority: 3\nEstimate: {value}")

    def test_boundary_and_zero_padding_preserve_normalized_result(self):
        self.assertEqual(
            parse("Estimate: 001440\nTask: Fold paper\nPriority: 05"),
            WorkRequest("Fold paper", 5, 1440),
        )

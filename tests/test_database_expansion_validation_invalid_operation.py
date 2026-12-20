import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_invalid_operation(self):
        with self.assertRaises(ValueError):
            simulate([None])


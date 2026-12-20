import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_integer(self):
        with self.assertRaises(ValueError):
            simulate(123)


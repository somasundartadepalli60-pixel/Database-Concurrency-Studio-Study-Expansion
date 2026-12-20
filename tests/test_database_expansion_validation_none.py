import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_none(self):
        with self.assertRaises(ValueError):
            simulate(None)


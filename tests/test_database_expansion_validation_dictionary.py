import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_dictionary(self):
        with self.assertRaises(ValueError):
            simulate({})


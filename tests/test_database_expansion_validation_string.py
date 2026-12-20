import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_string(self):
        with self.assertRaises(ValueError):
            simulate('invalid')


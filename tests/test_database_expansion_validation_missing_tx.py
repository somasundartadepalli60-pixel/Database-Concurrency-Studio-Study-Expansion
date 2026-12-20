import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_missing_tx(self):
        with self.assertRaises(ValueError):
            simulate([{'action': 'begin'}])


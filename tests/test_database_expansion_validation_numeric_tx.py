import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_numeric_tx(self):
        with self.assertRaises(ValueError):
            simulate([{'tx': 1, 'action': 'begin'}])


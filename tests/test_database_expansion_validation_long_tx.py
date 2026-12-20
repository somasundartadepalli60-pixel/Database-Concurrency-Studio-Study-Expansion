import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_long_tx(self):
        with self.assertRaises(ValueError):
            simulate([{'tx': 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx', 'action': 'begin'}])


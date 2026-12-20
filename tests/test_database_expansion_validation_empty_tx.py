import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_empty_tx(self):
        with self.assertRaises(ValueError):
            simulate([{'tx': '', 'action': 'begin'}])


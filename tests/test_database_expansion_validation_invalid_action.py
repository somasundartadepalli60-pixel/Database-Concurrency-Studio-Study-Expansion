import unittest
from engine import simulate


class DatabaseValidation(unittest.TestCase):
    def test_invalid_action(self):
        with self.assertRaises(ValueError):
            simulate([{'tx': 'T1', 'action': 'delete'}])


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_boundary_1(self):
        operations = [{'tx': 'T0', 'action': 'begin'}]
        r = simulate(operations)
        self.assertEqual(len(r['events']), 1)
        self.assertEqual(len(r['active']), 1)
        self.assertEqual(r['metrics']['ok'], 1)
        self.assertEqual(r['data'], {})


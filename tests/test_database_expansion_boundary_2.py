import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_boundary_2(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T1', 'action': 'begin'}]
        r = simulate(operations)
        self.assertEqual(len(r['events']), 2)
        self.assertEqual(len(r['active']), 2)
        self.assertEqual(r['metrics']['ok'], 2)
        self.assertEqual(r['data'], {})


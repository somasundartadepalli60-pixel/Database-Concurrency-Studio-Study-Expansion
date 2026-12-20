import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_boundary_10(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T4', 'action': 'begin'}, {'tx': 'T5', 'action': 'begin'}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T7', 'action': 'begin'}, {'tx': 'T8', 'action': 'begin'}, {'tx': 'T9', 'action': 'begin'}]
        r = simulate(operations)
        self.assertEqual(len(r['events']), 10)
        self.assertEqual(len(r['active']), 10)
        self.assertEqual(r['metrics']['ok'], 10)
        self.assertEqual(r['data'], {})


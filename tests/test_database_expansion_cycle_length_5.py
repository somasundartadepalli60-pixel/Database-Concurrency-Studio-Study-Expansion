import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_cycle_length_5(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T0', 'action': 'write', 'key': 'k0', 'value': 0}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'k1', 'value': 1}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'k2', 'value': 2}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T3', 'action': 'write', 'key': 'k3', 'value': 3}, {'tx': 'T4', 'action': 'begin'}, {'tx': 'T4', 'action': 'write', 'key': 'k4', 'value': 4}, {'tx': 'T0', 'action': 'write', 'key': 'k1', 'value': 0}, {'tx': 'T1', 'action': 'write', 'key': 'k2', 'value': 1}, {'tx': 'T2', 'action': 'write', 'key': 'k3', 'value': 2}, {'tx': 'T3', 'action': 'write', 'key': 'k4', 'value': 3}, {'tx': 'T4', 'action': 'write', 'key': 'k0', 'value': 4}]
        r = simulate(operations)
        self.assertEqual(r['events'][-1]['status'], 'deadlock')
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['metrics']['blocked'], 4)
        self.assertEqual(len(r['active']), 5)


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_cycle_length_11(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T0', 'action': 'write', 'key': 'k0', 'value': 0}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'k1', 'value': 1}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'k2', 'value': 2}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T3', 'action': 'write', 'key': 'k3', 'value': 3}, {'tx': 'T4', 'action': 'begin'}, {'tx': 'T4', 'action': 'write', 'key': 'k4', 'value': 4}, {'tx': 'T5', 'action': 'begin'}, {'tx': 'T5', 'action': 'write', 'key': 'k5', 'value': 5}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T6', 'action': 'write', 'key': 'k6', 'value': 6}, {'tx': 'T7', 'action': 'begin'}, {'tx': 'T7', 'action': 'write', 'key': 'k7', 'value': 7}, {'tx': 'T8', 'action': 'begin'}, {'tx': 'T8', 'action': 'write', 'key': 'k8', 'value': 8}, {'tx': 'T9', 'action': 'begin'}, {'tx': 'T9', 'action': 'write', 'key': 'k9', 'value': 9}, {'tx': 'T10', 'action': 'begin'}, {'tx': 'T10', 'action': 'write', 'key': 'k10', 'value': 10}, {'tx': 'T0', 'action': 'write', 'key': 'k1', 'value': 0}, {'tx': 'T1', 'action': 'write', 'key': 'k2', 'value': 1}, {'tx': 'T2', 'action': 'write', 'key': 'k3', 'value': 2}, {'tx': 'T3', 'action': 'write', 'key': 'k4', 'value': 3}, {'tx': 'T4', 'action': 'write', 'key': 'k5', 'value': 4}, {'tx': 'T5', 'action': 'write', 'key': 'k6', 'value': 5}, {'tx': 'T6', 'action': 'write', 'key': 'k7', 'value': 6}, {'tx': 'T7', 'action': 'write', 'key': 'k8', 'value': 7}, {'tx': 'T8', 'action': 'write', 'key': 'k9', 'value': 8}, {'tx': 'T9', 'action': 'write', 'key': 'k10', 'value': 9}, {'tx': 'T10', 'action': 'write', 'key': 'k0', 'value': 10}]
        r = simulate(operations)
        self.assertEqual(r['events'][-1]['status'], 'deadlock')
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['metrics']['blocked'], 10)
        self.assertEqual(len(r['active']), 11)


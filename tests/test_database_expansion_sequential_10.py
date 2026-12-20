import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_sequential_10(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T0', 'action': 'write', 'key': 'counter', 'value': 0}, {'tx': 'T0', 'action': 'commit'}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'counter', 'value': 1}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'counter', 'value': 2}, {'tx': 'T2', 'action': 'commit'}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T3', 'action': 'write', 'key': 'counter', 'value': 3}, {'tx': 'T3', 'action': 'commit'}, {'tx': 'T4', 'action': 'begin'}, {'tx': 'T4', 'action': 'write', 'key': 'counter', 'value': 4}, {'tx': 'T4', 'action': 'commit'}, {'tx': 'T5', 'action': 'begin'}, {'tx': 'T5', 'action': 'write', 'key': 'counter', 'value': 5}, {'tx': 'T5', 'action': 'commit'}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T6', 'action': 'write', 'key': 'counter', 'value': 6}, {'tx': 'T6', 'action': 'commit'}, {'tx': 'T7', 'action': 'begin'}, {'tx': 'T7', 'action': 'write', 'key': 'counter', 'value': 7}, {'tx': 'T7', 'action': 'commit'}, {'tx': 'T8', 'action': 'begin'}, {'tx': 'T8', 'action': 'write', 'key': 'counter', 'value': 8}, {'tx': 'T8', 'action': 'commit'}, {'tx': 'T9', 'action': 'begin'}, {'tx': 'T9', 'action': 'write', 'key': 'counter', 'value': 9}, {'tx': 'T9', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data']['counter'], 9)
        self.assertEqual(len(r['log']), 10)
        self.assertEqual([x['after'] for x in r['log']], list(range(10)))
        self.assertEqual(r['active'], [])
        self.assertEqual(r['metrics']['blocked'], 0)


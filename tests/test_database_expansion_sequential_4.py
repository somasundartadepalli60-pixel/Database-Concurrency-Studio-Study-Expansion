import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_sequential_4(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T0', 'action': 'write', 'key': 'counter', 'value': 0}, {'tx': 'T0', 'action': 'commit'}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'counter', 'value': 1}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'counter', 'value': 2}, {'tx': 'T2', 'action': 'commit'}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T3', 'action': 'write', 'key': 'counter', 'value': 3}, {'tx': 'T3', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data']['counter'], 3)
        self.assertEqual(len(r['log']), 4)
        self.assertEqual([x['after'] for x in r['log']], list(range(4)))
        self.assertEqual(r['active'], [])
        self.assertEqual(r['metrics']['blocked'], 0)


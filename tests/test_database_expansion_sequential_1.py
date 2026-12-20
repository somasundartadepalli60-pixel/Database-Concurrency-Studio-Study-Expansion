import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_sequential_1(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T0', 'action': 'write', 'key': 'counter', 'value': 0}, {'tx': 'T0', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data']['counter'], 0)
        self.assertEqual(len(r['log']), 1)
        self.assertEqual([x['after'] for x in r['log']], list(range(1)))
        self.assertEqual(r['active'], [])
        self.assertEqual(r['metrics']['blocked'], 0)


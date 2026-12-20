import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_independent_records_8(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'a', 'value': 8}, {'tx': 'T2', 'action': 'write', 'key': 'b', 'value': 16}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'a': 8, 'b': 16})
        self.assertEqual(r['metrics']['blocked'], 0)
        self.assertEqual(r['metrics']['deadlock'], 0)
        self.assertEqual(len(r['log']), 2)
        self.assertEqual(r['active'], [])


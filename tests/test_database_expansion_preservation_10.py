import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_preservation_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 10}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'x', 'value': 110}, {'tx': 'T2', 'action': 'rollback'}]
        r = simulate(operations)
        self.assertEqual(r['data']['x'], 10)
        self.assertEqual(len(r['log']), 1)
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})


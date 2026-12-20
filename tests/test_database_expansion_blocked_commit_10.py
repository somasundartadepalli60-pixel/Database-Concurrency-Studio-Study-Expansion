import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_blocked_commit_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'shared', 'value': 10}, {'tx': 'T2', 'action': 'write', 'key': 'private', 'value': 11}, {'tx': 'T2', 'action': 'read', 'key': 'shared'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['events'][-1]['status'], 'blocked')
        self.assertEqual(r['data'], {})
        self.assertEqual(r['log'], [])
        self.assertEqual(r['active'], ['T1', 'T2'])
        self.assertEqual(r['metrics']['blocked'], 2)


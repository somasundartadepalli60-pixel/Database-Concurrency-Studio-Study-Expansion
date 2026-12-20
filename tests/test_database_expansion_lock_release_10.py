import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_lock_release_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 10}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['events'][3]['status'], 'blocked')
        self.assertEqual(r['events'][5]['status'], 'ok')
        self.assertEqual(r['events'][5]['value'], 10)
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(r['active'], [])


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_commit_6(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'balance', 'value': 6}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'balance': 6})
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(len(r['log']), 1)
        self.assertEqual(r['log'][0]['after'], 6)
        self.assertIsNone(r['log'][0]['before'])


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_commit_3(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'balance', 'value': 3}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'balance': 3})
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(len(r['log']), 1)
        self.assertEqual(r['log'][0]['after'], 3)
        self.assertIsNone(r['log'][0]['before'])


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_logging_3(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 3}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'x', 'value': 13}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(len(r['log']), 2)
        self.assertIsNone(r['log'][0]['before'])
        self.assertEqual(r['log'][0]['after'], 3)
        self.assertEqual(r['log'][1]['before'], 3)
        self.assertEqual(r['log'][1]['after'], 13)
        self.assertEqual(r['data']['x'], 13)


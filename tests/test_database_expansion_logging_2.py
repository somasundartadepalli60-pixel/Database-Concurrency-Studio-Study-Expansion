import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_logging_2(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 2}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'write', 'key': 'x', 'value': 12}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(len(r['log']), 2)
        self.assertIsNone(r['log'][0]['before'])
        self.assertEqual(r['log'][0]['after'], 2)
        self.assertEqual(r['log'][1]['before'], 2)
        self.assertEqual(r['log'][1]['after'], 12)
        self.assertEqual(r['data']['x'], 12)


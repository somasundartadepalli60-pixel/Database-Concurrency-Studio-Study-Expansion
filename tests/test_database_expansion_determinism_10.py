import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_determinism_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 10}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r, simulate(operations))
        self.assertEqual(len(r['events']), len(operations))
        self.assertEqual([e['step'] for e in r['events']], list(range(1, len(operations)+1)))


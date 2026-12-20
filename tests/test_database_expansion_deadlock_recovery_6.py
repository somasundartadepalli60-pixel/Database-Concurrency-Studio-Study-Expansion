import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_deadlock_recovery_6(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'a', 'value': 6}, {'tx': 'T2', 'action': 'write', 'key': 'b', 'value': 6}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 7}, {'tx': 'T2', 'action': 'write', 'key': 'a', 'value': 8}, {'tx': 'T2', 'action': 'rollback'}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 9}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['data'], {'a': 6, 'b': 9})
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(r['events'][-1]['waits'], {})


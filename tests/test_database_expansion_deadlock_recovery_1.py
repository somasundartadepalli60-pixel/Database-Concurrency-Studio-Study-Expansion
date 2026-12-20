import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_deadlock_recovery_1(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'a', 'value': 1}, {'tx': 'T2', 'action': 'write', 'key': 'b', 'value': 1}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 2}, {'tx': 'T2', 'action': 'write', 'key': 'a', 'value': 3}, {'tx': 'T2', 'action': 'rollback'}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 4}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['data'], {'a': 1, 'b': 4})
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(r['events'][-1]['waits'], {})


import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_deadlock_recovery_2(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'a', 'value': 2}, {'tx': 'T2', 'action': 'write', 'key': 'b', 'value': 2}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 3}, {'tx': 'T2', 'action': 'write', 'key': 'a', 'value': 4}, {'tx': 'T2', 'action': 'rollback'}, {'tx': 'T1', 'action': 'write', 'key': 'b', 'value': 5}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['data'], {'a': 2, 'b': 5})
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})
        self.assertEqual(r['events'][-1]['waits'], {})


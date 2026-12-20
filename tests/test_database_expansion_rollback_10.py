import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_rollback_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'record', 'value': 10}, {'tx': 'T1', 'action': 'rollback'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {})
        self.assertEqual(r['log'], [])
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})


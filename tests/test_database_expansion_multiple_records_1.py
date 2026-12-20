import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_multiple_records_1(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'key0', 'value': 0}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'key0': 0})
        self.assertEqual(len(r['log']), 1)
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})


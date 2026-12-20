import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_multiple_records_4(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'key0', 'value': 0}, {'tx': 'T1', 'action': 'write', 'key': 'key1', 'value': 10}, {'tx': 'T1', 'action': 'write', 'key': 'key2', 'value': 20}, {'tx': 'T1', 'action': 'write', 'key': 'key3', 'value': 30}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'key0': 0, 'key1': 10, 'key2': 20, 'key3': 30})
        self.assertEqual(len(r['log']), 4)
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})


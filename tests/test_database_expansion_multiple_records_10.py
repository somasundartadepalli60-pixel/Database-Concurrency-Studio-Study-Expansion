import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_multiple_records_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'key0', 'value': 0}, {'tx': 'T1', 'action': 'write', 'key': 'key1', 'value': 10}, {'tx': 'T1', 'action': 'write', 'key': 'key2', 'value': 20}, {'tx': 'T1', 'action': 'write', 'key': 'key3', 'value': 30}, {'tx': 'T1', 'action': 'write', 'key': 'key4', 'value': 40}, {'tx': 'T1', 'action': 'write', 'key': 'key5', 'value': 50}, {'tx': 'T1', 'action': 'write', 'key': 'key6', 'value': 60}, {'tx': 'T1', 'action': 'write', 'key': 'key7', 'value': 70}, {'tx': 'T1', 'action': 'write', 'key': 'key8', 'value': 80}, {'tx': 'T1', 'action': 'write', 'key': 'key9', 'value': 90}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data'], {'key0': 0, 'key1': 10, 'key2': 20, 'key3': 30, 'key4': 40, 'key5': 50, 'key6': 60, 'key7': 70, 'key8': 80, 'key9': 90})
        self.assertEqual(len(r['log']), 10)
        self.assertEqual(r['active'], [])
        self.assertEqual(r['events'][-1]['locks'], {})


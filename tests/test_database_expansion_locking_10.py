import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_locking_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'shared', 'value': 10}, {'tx': 'T2', 'action': 'write', 'key': 'shared', 'value': 110}]
        r = simulate(operations)
        self.assertEqual(r['events'][-1]['status'], 'blocked')
        self.assertEqual(r['events'][-1]['locks'], {'shared': 'T1'})
        self.assertEqual(r['events'][-1]['waits'], {'T2': ['T1']})
        self.assertEqual(r['metrics']['blocked'], 1)
        self.assertEqual(r['data'], {})


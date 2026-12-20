import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_deadlock_9(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'record_a_9', 'value': 9}, {'tx': 'T2', 'action': 'write', 'key': 'record_b_9', 'value': 9}, {'tx': 'T1', 'action': 'write', 'key': 'record_b_9', 'value': 10}, {'tx': 'T2', 'action': 'write', 'key': 'record_a_9', 'value': 10}]
        r = simulate(operations)
        self.assertEqual(r['events'][-2]['status'], 'blocked')
        self.assertEqual(r['events'][-1]['status'], 'deadlock')
        self.assertEqual(r['metrics']['deadlock'], 1)
        self.assertEqual(r['events'][-1]['waits'], {'T1': ['T2'], 'T2': ['T1']})


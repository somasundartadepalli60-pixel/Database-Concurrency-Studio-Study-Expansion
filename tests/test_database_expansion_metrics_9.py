import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_metrics_9(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'x', 'value': 9}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'read', 'key': 'x'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['metrics']['blocked'], 9)
        for status in ('ok', 'blocked', 'deadlock'):
            self.assertEqual(r['metrics'][status], sum(e['status'] == status for e in r['events']))
        self.assertEqual(len(r['events']), len(operations))
        self.assertEqual(r['active'], [])


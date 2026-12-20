import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_lifecycle_9(self):
        operations = [{'tx': 'T9', 'action': 'read', 'key': 'x'}, {'tx': 'T9', 'action': 'begin'}, {'tx': 'T9', 'action': 'begin'}, {'tx': 'T9', 'action': 'commit'}, {'tx': 'T9', 'action': 'rollback'}]
        r = simulate(operations)
        self.assertEqual(r['events'][0]['status'], 'not active')
        self.assertEqual(r['events'][2]['status'], 'already active')
        self.assertEqual(r['events'][4]['status'], 'not active')
        self.assertEqual(r['active'], [])
        self.assertEqual(r['data'], {})


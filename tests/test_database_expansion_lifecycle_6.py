import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_lifecycle_6(self):
        operations = [{'tx': 'T6', 'action': 'read', 'key': 'x'}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T6', 'action': 'commit'}, {'tx': 'T6', 'action': 'rollback'}]
        r = simulate(operations)
        self.assertEqual(r['events'][0]['status'], 'not active')
        self.assertEqual(r['events'][2]['status'], 'already active')
        self.assertEqual(r['events'][4]['status'], 'not active')
        self.assertEqual(r['active'], [])
        self.assertEqual(r['data'], {})


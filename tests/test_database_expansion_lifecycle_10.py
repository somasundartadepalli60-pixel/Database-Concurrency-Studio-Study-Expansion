import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_lifecycle_10(self):
        operations = [{'tx': 'T10', 'action': 'read', 'key': 'x'}, {'tx': 'T10', 'action': 'begin'}, {'tx': 'T10', 'action': 'begin'}, {'tx': 'T10', 'action': 'commit'}, {'tx': 'T10', 'action': 'rollback'}]
        r = simulate(operations)
        self.assertEqual(r['events'][0]['status'], 'not active')
        self.assertEqual(r['events'][2]['status'], 'already active')
        self.assertEqual(r['events'][4]['status'], 'not active')
        self.assertEqual(r['active'], [])
        self.assertEqual(r['data'], {})


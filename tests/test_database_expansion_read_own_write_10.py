import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_read_own_write_10(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'item', 'value': 10}, {'tx': 'T1', 'action': 'read', 'key': 'item'}, {'tx': 'T1', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['events'][2]['value'], 10)
        self.assertEqual(r['events'][2]['status'], 'ok')
        self.assertEqual(r['data']['item'], 10)


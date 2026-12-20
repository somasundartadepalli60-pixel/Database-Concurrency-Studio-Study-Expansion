import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_value_type_0(self):
        operations = [{'tx': 'T1', 'action': 'begin'}, {'tx': 'T1', 'action': 'write', 'key': 'value', 'value': None}, {'tx': 'T1', 'action': 'commit'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T2', 'action': 'read', 'key': 'value'}, {'tx': 'T2', 'action': 'commit'}]
        r = simulate(operations)
        self.assertEqual(r['data']['value'], None)
        self.assertEqual(r['events'][4]['value'], None)
        self.assertEqual(r['log'][0]['after'], None)
        self.assertEqual(r['active'], [])


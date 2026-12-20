import unittest
from engine import simulate


class DatabaseRegression(unittest.TestCase):
    def test_boundary_50(self):
        operations = [{'tx': 'T0', 'action': 'begin'}, {'tx': 'T1', 'action': 'begin'}, {'tx': 'T2', 'action': 'begin'}, {'tx': 'T3', 'action': 'begin'}, {'tx': 'T4', 'action': 'begin'}, {'tx': 'T5', 'action': 'begin'}, {'tx': 'T6', 'action': 'begin'}, {'tx': 'T7', 'action': 'begin'}, {'tx': 'T8', 'action': 'begin'}, {'tx': 'T9', 'action': 'begin'}, {'tx': 'T10', 'action': 'begin'}, {'tx': 'T11', 'action': 'begin'}, {'tx': 'T12', 'action': 'begin'}, {'tx': 'T13', 'action': 'begin'}, {'tx': 'T14', 'action': 'begin'}, {'tx': 'T15', 'action': 'begin'}, {'tx': 'T16', 'action': 'begin'}, {'tx': 'T17', 'action': 'begin'}, {'tx': 'T18', 'action': 'begin'}, {'tx': 'T19', 'action': 'begin'}, {'tx': 'T20', 'action': 'begin'}, {'tx': 'T21', 'action': 'begin'}, {'tx': 'T22', 'action': 'begin'}, {'tx': 'T23', 'action': 'begin'}, {'tx': 'T24', 'action': 'begin'}, {'tx': 'T25', 'action': 'begin'}, {'tx': 'T26', 'action': 'begin'}, {'tx': 'T27', 'action': 'begin'}, {'tx': 'T28', 'action': 'begin'}, {'tx': 'T29', 'action': 'begin'}, {'tx': 'T30', 'action': 'begin'}, {'tx': 'T31', 'action': 'begin'}, {'tx': 'T32', 'action': 'begin'}, {'tx': 'T33', 'action': 'begin'}, {'tx': 'T34', 'action': 'begin'}, {'tx': 'T35', 'action': 'begin'}, {'tx': 'T36', 'action': 'begin'}, {'tx': 'T37', 'action': 'begin'}, {'tx': 'T38', 'action': 'begin'}, {'tx': 'T39', 'action': 'begin'}, {'tx': 'T40', 'action': 'begin'}, {'tx': 'T41', 'action': 'begin'}, {'tx': 'T42', 'action': 'begin'}, {'tx': 'T43', 'action': 'begin'}, {'tx': 'T44', 'action': 'begin'}, {'tx': 'T45', 'action': 'begin'}, {'tx': 'T46', 'action': 'begin'}, {'tx': 'T47', 'action': 'begin'}, {'tx': 'T48', 'action': 'begin'}, {'tx': 'T49', 'action': 'begin'}]
        r = simulate(operations)
        self.assertEqual(len(r['events']), 50)
        self.assertEqual(len(r['active']), 50)
        self.assertEqual(r['metrics']['ok'], 50)
        self.assertEqual(r['data'], {})


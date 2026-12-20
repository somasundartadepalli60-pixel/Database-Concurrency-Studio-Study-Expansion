"""Data-driven regression suite; original source identifiers are stored in the manifest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio_shared.test_loader import register_cases
from engine import simulate
import unittest


def case_0000(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(result['metrics']['blocked'], _case_values[1])
    self.assertEqual(result['data']['shared'], _case_values[2])
    self.assertEqual(result['active'], [])
    self.assertEqual(result['events'][-1]['locks'], {})


def case_0001(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(len(result['log']), _case_values[1])
    self.assertEqual(result['data']['counter'], _case_values[2])
    self.assertEqual(result['log'][0]['before'], None)
    self.assertEqual([x['after'] for x in result['log']], list(range(_case_values[3])))
    self.assertEqual(result['active'], [])


def case_0002(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(result['metrics']['deadlock'], 1)
    self.assertEqual(result['events'][-1]['status'], 'deadlock')
    self.assertEqual(result['metrics']['blocked'], _case_values[1])


def case_0003(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(len(result['events']), _case_values[1])
    self.assertEqual(len(result['active']), _case_values[2])
    self.assertEqual(result['metrics']['ok'], _case_values[3])
    self.assertEqual(result['events'][-1]['step'], _case_values[4])


def case_0004(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    reads = [e['value'] for e in result['events'] if e['action'] == 'read']
    self.assertEqual(reads, list(range(_case_values[1])))
    self.assertEqual(len(result['data']), _case_values[2])
    self.assertEqual(len(result['log']), _case_values[3])


def case_0005(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(result['data'], _case_values[1])
    self.assertEqual(len(result['log']), _case_values[2])
    self.assertEqual(result['active'], [])
    self.assertEqual(result['events'][-1]['locks'], {})


def case_0006(self, _case_values):
    operations = _case_values[0]
    result = simulate(operations)
    self.assertEqual(result['metrics']['blocked'], _case_values[1])
    self.assertEqual(result['data'], {})
    self.assertEqual(result['events'][-1]['locks'], {})
    self.assertEqual(result['active'], [])


def case_0007(self, _case_values):
    operations = [dict(tx='a', action='begin'), dict(tx='a', action='write', key=_case_values[0], value=_case_values[1]), dict(tx='b', action='begin'), dict(tx='b', action='read', key=_case_values[2]), dict(tx='a', action=_case_values[3]), dict(tx='b', action='read', key=_case_values[4])]
    result = simulate(operations)
    self.assertEqual(result['metrics']['blocked'], 1)
    self.assertEqual(result['events'][-1]['value'], _case_values[5])


def case_0008(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=10), dict(tx='a', action='commit')])
    self.assertEqual(result['log'][-1]['after'], 10)
    self.assertEqual(result['data']['x'], 10)


def case_0009(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='b', action='begin'), dict(tx='a', action='write', key='x', value=1), dict(tx='b', action='write', key='y', value=2), dict(tx='a', action='read', key='y'), dict(tx='b', action='read', key='x')])
    self.assertEqual(result['events'][-1]['status'], 'deadlock')


def case_0010(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='begin')])
    self.assertEqual(result['events'][-1]['status'], 'already active')


def case_0011(self, _case_values):
    result = simulate([dict(tx='a', action='commit')])
    self.assertEqual(result['events'][-1]['status'], 'not active')


def case_0012(self, _case_values):
    with self.assertRaises(ValueError):
        simulate([dict(tx='a', action='invalid')])


def case_0013(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=1), dict(tx='a', action='rollback')])
    self.assertEqual(result['events'][-1]['locks'], {})


def case_0014(self, _case_values):
    with self.assertRaises(ValueError):
        simulate([dict(tx='a', action='begin')] * 501)


def case_0015(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=10), dict(tx='a', action='rollback')])
    self.assertEqual(result['log'], [])
    self.assertEqual(result['data'], {})


def case_0016(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='a', action='commit')])
    self.assertEqual(result['data']['x'], _case_values[1])


def case_0017(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='b', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='b', action='write', key='y', value=50), dict(tx='a', action='commit'), dict(tx='b', action='commit')])
    self.assertEqual(result['data']['x'], _case_values[1])
    self.assertEqual(result['data']['y'], 50)


def case_0018(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='a', action='write', key='y', value=20), dict(tx='a', action='write', key='z', value=30), dict(tx='a', action='commit')])
    self.assertEqual(result['data']['x'], _case_values[1])
    self.assertEqual(result['data']['y'], 20)
    self.assertEqual(result['data']['z'], 30)


def case_0019(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=5), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='a', action='commit')])
    self.assertEqual(result['data']['x'], _case_values[1])


def case_0020(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='a', action=_case_values[1]), dict(tx='b', action='begin'), dict(tx='b', action='write', key='x', value=_case_values[2]), dict(tx='b', action='commit')])
    self.assertEqual(result['data']['x'], _case_values[3])


def case_0021(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0]), dict(tx='a', action='rollback')])
    self.assertNotIn('x', result['data'])


def case_0022(self, _case_values):
    result = simulate([dict(tx='a', action='begin'), dict(tx='a', action='write', key='x', value=_case_values[0])])
    self.assertNotIn('x', result['data'])


class ConsolidatedRegression(unittest.TestCase):
    """Original test cases, one independently reported result per scenario."""
    pass

register_cases(ConsolidatedRegression, globals(), Path(__file__).with_name("consolidated_cases.json"))

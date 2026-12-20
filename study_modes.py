from study.mode import Mode, factor, target
from engine import simulate

def transaction_metrics(result):
    rows=result['events']
    completed=sum(e['status']=='ok' and e['action']=='commit' for e in rows)
    aborted=sum(e['status']=='ok' and e['action']=='rollback' for e in rows)
    return {**result['metrics'],'commits':completed,'rollbacks':aborted,
            'open_transactions':len(result['active']),'committed_keys':len(result['data']),
            'peak_locks':max((len(e['locks']) for e in rows),default=0)}

def operation(tx,action,key='',value=None):
    return {'tx':tx,'action':action,'key':key,'value':value}

scenario=[operation('A','begin'),operation('B','begin'),operation('A','write','x',1),
          operation('B','write','y',2),operation('A','read','y'),operation('B','read','x'),
          operation('B','rollback'),operation('A','read','y'),operation('A','commit')]
MODES={'locking':Mode('Transaction contention',simulate,transaction_metrics,
       ('ok','blocked','deadlock','commits','rollbacks','open_transactions','committed_keys','peak_locks'),
       scenario,(factor('/5/key','x','z'),factor('/6/action','rollback','commit')),
       (target('deadlock','max',0),target('open_transactions','max',0)),None)}

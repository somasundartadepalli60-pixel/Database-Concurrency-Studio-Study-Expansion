"""Deterministic educational transaction and lock simulator."""
def simulate(operations):
    if not isinstance(operations,list) or len(operations)>500: raise ValueError('Expected up to 500 operations')
    data={}; active={}; locks={}; events=[]; waiting={}; log=[]
    def cycle(start,node,seen):
        if node in seen: return False
        seen.add(node)
        return any(x==start or cycle(start,x,seen) for x in waiting.get(node,[]))
    def release(t):
        for key in list(locks):
            if locks[key]==t: del locks[key]
        waiting.pop(t,None)
        for v in waiting.values(): v.discard(t)
    for i,op in enumerate(operations):
        if not isinstance(op,dict): raise ValueError('Invalid operation')
        t=op.get('tx'); action=op.get('action'); key=op.get('key','')
        if not isinstance(t,str) or not t or len(t)>64 or not isinstance(key,str) or len(key)>64: raise ValueError('Invalid identifier')
        if action not in ('begin','read','write','commit','rollback'): raise ValueError('Invalid action')
        status='ok'; value=None
        if action=='begin':
            if t in active: status='already active'
            else: active[t]={}
        elif t not in active: status='not active'
        elif action in ('commit','rollback'):
            if action=='commit' and waiting.get(t): status='blocked'
            else:
                if action=='commit':
                    for k,v in active[t].items():
                        log.append({'tx':t,'key':k,'before':data.get(k),'after':v}); data[k]=v
                del active[t]; release(t)
        elif not key: raise ValueError('Key required')
        elif locks.get(key) not in (None,t):
            waiting.setdefault(t,set()).add(locks[key]); status='deadlock' if cycle(t,t,set()) else 'blocked'
        else:
            waiting.pop(t,None); locks[key]=t
            if action=='write':
                value=op.get('value'); active[t][key]=value
            else: value=active[t].get(key,data.get(key))
        events.append({'step':i+1,'tx':t,'action':action,'key':key,'status':status,'value':value,'locks':dict(locks),'waits':{k:sorted(v) for k,v in waiting.items()}})
    return {'events':events,'data':data,'log':log,'active':sorted(active),'metrics':{s:sum(e['status']==s for e in events) for s in ('ok','blocked','deadlock')}}

"""Specify the expected result directly in native trees, independently of the executor."""
from copy import deepcopy
from itertools import product
from collections import Counter
import json

SW='Cisco-IOS-XE-switch:'
V=SW+'vlan'
def expected(case):
    final=deepcopy(case['state'])
    rows=final['Cisco-IOS-XE-native:native']['interface']['GigabitEthernet']
    goal=case['goal']
    lookup={f'Gi{i["name"]}':i['switchport-config']['switchport'] for i in rows}
    desk=lookup[goal['port']]
    existing=desk.get(SW+'voice',{}).get(V,{}).get(V)
    if existing is not None and existing!=goal['v'] and not case['allow']:
        return 8,final
    required={SW+'access':{V:{V:goal['d']}},SW+'voice':{V:{V:goal['v']}}}
    code=int(desk.get(SW+'access')!=required[SW+'access'])
    if desk.get(SW+'voice')!=required[SW+'voice']:code+=2
    desk.update(required)
    path=lookup[goal['link']][SW+'trunk'][SW+'allowed'][SW+'vlan-v2'][SW+'vlan-choices']
    vs={int(x) for x in path[SW+'vlans'].split(',')}
    if goal['v'] not in vs:
        code+=4
        vs.add(goal['v'])
    path[SW+'vlans']=','.join(str(q) for q in sorted(vs))
    return code,final

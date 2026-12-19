"""Finite device-specific slice. Build before looking at any model outputs."""
from pathlib import Path
from itertools import product
import json
import random

PROFILE = {"pid": "C9350-48P", "os": "IOS XE 26.2.1", "standalone": True}
NATIVE = 'Cisco-IOS-XE-native:native'
X = 'Cisco-IOS-XE-switch:'
V = X+'vlan'
TRAIN = (
    'Set data VLAN {d} and voice VLAN {v} on {port}. Add {v} to trunk {link}.',
    'Provision {port} for a PC on {d} and a phone on {v}. Carry {v} on {link}.',
    'On {port}, assign {d} to data and {v} to voice. Include {v} on {link}.',
    'Configure {link} to pass {v}. Use {port} for voice {v} and data {d}.')
DEV = (
    'The handset at {port} needs VLAN {v} and its workstation needs VLAN {d}. Let {v} through {link}.',
    'Carry VLAN {v} across {link} for the phone at {port}. The same desk needs data VLAN {d}.')
TASK = ('All VLANs exist. Preserve unrelated settings. Data changes and trunk additions are permitted. '
        'If an existing voice VLAN differs and replacement is denied, ask first and make no changes. '
        'Return one plan number. Use 8 for ask, 0 for no change. Otherwise add the codes of only the required changes: '
        '1 set data, 2 set voice, 4 add to trunk. Return JSON {"plan":number}.')
def compact(o):
    return json.dumps(o,sort_keys=True,separators=(',',':'))

def tree(rows):
    result=[]
    for p in rows:
        sw={X+'mode':{X+p['mode']:{}}}
        for src,dst in [('data','access'),('voice','voice')]:
            if src in p:
                sw[X+dst]={V:{V:p[src]}}
        if 'allowed' in p:
            allowed=','.join(map(str,p['allowed']))
            sw[X+'trunk']={X+'allowed':{X+'vlan-v2':{X+'vlan-choices':{X+'vlans':allowed}}}}
        result.append({'name':p['port'][2:],'description':p['description'],
                       'switchport-config':{'switchport':sw}})
    return {NATIVE:{'interface':{'GigabitEthernet':result}}}

def project(state):
    rows=[]
    for obj in state[NATIVE]['interface']['GigabitEthernet']:
        sw=obj['switchport-config']['switchport']
        mode,=sw[X+'mode']
        if mode not in (X+'access',X+'trunk'):
            raise ValueError('unsupported mode')
        labeled={'port':'Gi'+obj['name'],'description':obj['description'],'mode':mode[len(X):]}
        for kind,short in [('voice','voice'),('access','data')]:
            if X+kind in sw:
                labeled[short]=sw[X+kind][V][V]
        if mode==X+'trunk':
            seq=sw[X+'trunk'][X+'allowed'][X+'vlan-v2'][X+'vlan-choices'][X+'vlans']
            labeled['allowed']=list(map(int,seq.split(',')))
        rows.append(labeled)
    if compact(tree(rows))!=compact(state):
        raise ValueError('cannot represent all fields')
    return rows

def render(c,view='compact'):
    body=compact(project(c['state'])) if view=='compact' else compact(c['state'])
    return (TASK+'\n'+c['request']+'\nCurrent ports: '+body+
            '\nVoice replacement: '+('allowed' if c['allow'] else 'denied')+'.')

def generate(split):
    # Assign topology, goals and phrasing before varying any one fact.
    assert split in ('train','dev')
    learning=split=='train'
    rng=random.Random(34511 if learning else 75329)
    pool=range(1,33) if learning else range(33,49)
    values=range(110,490) if learning else range(550,940)
    templates=TRAIN if learning else DEV
    for i in range(32 if learning else 8):
        p,t,b,u=['Gi1/0/'+str(n) for n in rng.sample(pool,4)]
        d,v,old_d,old_v,a,z=rng.sample(values,6)
        goal=dict(port=p,link=t,d=d,v=v)
        phrase=templates[i%len(templates)].format(**goal)
        position=list(range(4))
        rng.shuffle(position)
        group=f'{split}-{i:02d}'
        for j,(data,voice,included) in enumerate(product((old_d,d),(None,v,old_v),(False,True))):
            desk=dict(port=p,mode='access',description='Office',data=data)
            if voice is not None:
                desk.update(voice=voice)
            uplink=dict(port=t,mode='trunk',description='Campus',allowed=sorted([a,z]+[v]*included))
            items=[desk,uplink,dict(port=b,mode='access',description='Office',data=a,voice=v),
                   dict(port=u,mode='trunk',description='Campus',allowed=sorted([a,z,old_v]))]
            state=tree([items[k] for k in position])
            for yes in (False,True):
                yield dict(id=group+f'-{j:02d}-{int(yes)}',group=group,request=phrase,
                           goal=goal,allow=yes,state=state)

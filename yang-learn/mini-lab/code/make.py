"""Synthetic training and development examples. Run before fitting any heads."""
from itertools import product
from pathlib import Path
import json,random,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
ROLES=['target','protected','data','voice','description','enable','disable']
FIELDS={'desk':('data','voice'),'turnup':('enabled','description'),
        'both':('data','voice','enabled','description')}
LEX=re.compile(r'Gi1/0/\d+|\b\d+\b|"[A-Z]+-\d+"|\b(?:enable|disable)\b',re.I)
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def spans(x):
    k=x.index('Request: ')
    return list(LEX.finditer(x,k))
def text(r,novel):
    t,p,g=r['target'],r['protected'],r['goals']
    ts='enable' if g.get('enabled') else 'disable'
    fmt=({'target':'Make the change on {}.', 'protected':'Do not modify {}.',
          'data':'Computers belong on VLAN {}.', 'voice':'Phones belong on VLAN {}.',
          'description':'The port should be labeled "{}".','enabled':'Please {} this interface.'}
         if novel else
         {'target':'Apply the profile to {}.', 'protected':'Keep {} unchanged.',
          'data':'Set the data VLAN to {}.', 'voice':'Set the voice VLAN to {}.',
          'description':'Set the description to "{}".','enabled':'Administratively {} the port.'})
    tokens={'target':t,'protected':p,**g,'enabled':ts}
    req=' '.join(fmt[x].format(tokens[x]) for x in r['port_order'])
    recipe=' '.join(fmt[x].format(tokens[x]) for x in r['field_order'])
    auth='allowed' if r['allow'] else 'denied'
    prompt=('State: '+canonical(r['state'])+' Replacement: '+auth+
        '. Request: '+req+' Instructions: '+recipe)
    roles=r['port_order']+[ts if x=='enabled' else x for x in r['field_order']]
    matches=spans(prompt)
    assert len(matches)==len(roles)
    for m,label in zip(matches,roles):
        assert m.group().strip('"')==str(tokens['enabled' if label in ('enable','disable') else label])
    return dict(request=req,instructions=recipe,prompt=prompt,roles=roles)

def reference(r):
    old=r['state'][r['target']]
    delta={k:v for k,v in r['goals'].items() if v!=old.get(k)}
    conflicts=sorted(k for k in delta if k in ('voice','description') and k in old)
    deny=bool(conflicts) and not r['allow']
    wanted=dict(r['state'])
    if not deny:wanted[r['target']]={**old,**r['goals']}
    return dict(conflicts=conflicts,decision='ask' if deny else 'edit' if delta else 'keep',
                expected=wanted,edits={} if deny else delta)
def blocks(group,family,count,seed):
    randomizer=random.Random(seed)
    train=group=='train'
    ids=range(1,33) if train else range(33,49)
    vlans=range(110,490) if train else range(550,940)
    for i in range(count):
        t,p=['Gi1/0/'+str(k) for k in randomizer.sample(ids,2)]
        d,v,old_d,old_v,other_d,other_v=randomizer.sample(vlans,6)
        title='LAB-'+str(randomizer.randrange(100,490) if train else randomizer.randrange(550,940))
        goal={'data':d,'voice':v,'description':title,'enabled':bool(i%2)}
        fields=FIELDS[family]
        goals={k:goal[k] for k in fields}
        port_order=['target','protected']
        if (i//2)%2:port_order.reverse()
        order=list(fields)
        if len(order)==2:
            if i%2:order.reverse()
        else:randomizer.shuffle(order)
        other={'description':'ROOM-'+str(other_d),'data':other_d,'voice':other_v,'enabled':bool(i%2)}
        # Work backward from the requested state. The combined case changes an
        # ordinary fact in one profile and a sensitive fact in the other.
        ordinary,sensitive=fields[0],fields[1]
        if family=='both':
            ordinary,sensitive=('data','description') if i<2 else ('enabled','voice')
        original={'data':old_d,'voice':old_v,'description':'OLD-'+str(old_v),'enabled':not goal['enabled']}
        for j,(ok,mode,allow) in enumerate(product([True,False],['correct','absent','different'],[False,True])):
            row={**original,**goals}
            if not ok:row[ordinary]=original[ordinary]
            if mode=='absent':del row[sensitive]
            if mode=='different':row[sensitive]=original[sensitive]
            record=dict(id=f'{group}-{family}-{i:02d}-{j:02d}',group=group,family=family,
                        target=t,protected=p,port_order=port_order,field_order=order,
                        goals=goals,state={t:row,p:other},allow=allow)
            record.update(text(record,group=='reworded'))
            record.update(reference(record))
            yield record
def dataset():
    for fam,seed in [('desk',5811),('turnup',9234)]:
        yield from blocks('train',fam,8,seed)
        yield from blocks('familiar',fam,4,seed+301)
    yield from blocks('composed','both',4,81132)
    yield from blocks('reworded','both',4,81132)
def load():
    return [json.loads(l) for l in (ROOT/'data/examples.jsonl').read_text().splitlines()]
if __name__=='__main__':
    rows=list(dataset())
    assert len({x['prompt'] for x in rows})==len(rows)==384
    loc=ROOT/'data/examples.jsonl'
    loc.write_text(''.join(canonical(x)+'\n' for x in rows))
    print(len(rows),hashlib.sha256(loc.read_bytes()).hexdigest())

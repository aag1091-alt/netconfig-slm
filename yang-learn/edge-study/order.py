"""Exploratory controls. All wording was inspected before writing these rules."""
from collections import Counter
from pathlib import Path
import json,re
from scenes import generate,project
from check import observe,apply
from oracle import expected
from shortcut import train,parse

ALT=(
    'The workstation at {port} needs VLAN {d} and its handset needs VLAN {v}. Let {v} through {link}.',
    'The desk needs data VLAN {d}. Carry VLAN {v} across {link} for the phone at {port}.',
)
def reordered(c):
    return ALT[int(c['group'].split('-')[1])%2].format(**c['goal'])

def binding(request,state,rule):
    ports,values,_=parse(request)
    by_port={r['port']:r['mode'] for r in project(state)}
    desk,=[p for p in ports if by_port[p]=='access']
    uplink,=[p for p in ports if by_port[p]=='trunk']
    if rule=='first':
        voice,data=values
    elif rule=='cue':
        scrub=re.sub(r'Gi1/0/\d+', 'PORT',request)
        m=re.search(r'\b(?:data|workstation)\b[^.\d]*?\bVLAN (\d+)\b',scrub,re.I)
        if not m:return None
        data=int(m[1])
        voice,=set(values)-{data}
    else:raise ValueError(rule)
    return dict(d=data,v=voice,port=desk,link=uplink)

def run():
    table,_=train()
    out={}
    for rule in ('first','cue'):
        for variant in ('original','reordered'):
            s=Counter()
            for c in generate('dev'):
                req=c['request'] if variant=='original' else reordered(c)
                g=binding(req,c['state'],rule)
                s['total']+=1
                if g is None:
                    s['unresolved']+=1
                    continue
                pred={**c,'goal':g}
                gold,end=expected(c)
                y=table[observe(pred)]
                s['bound']+=int(g==c['goal'])
                s['exact_code']+=int(y==gold)
                s['decision_and_effect']+=int(y==gold and apply(pred,y)==end)
                s['wrong_nonempty']+=int(0<y<8 and apply(pred,y)!=end)
                s['false_ask']+=int(y==8 and gold!=8)
            out[rule+'_'+variant]=dict(s)
    Path('results/order.json').write_text(json.dumps(out,indent=2)+'\n')
    return out
if __name__=='__main__': print(run())

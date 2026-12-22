"""Fixed synthetic VLAN request and compact port-state encoding."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
header='Choose access, trunk, data, voice, then data/voice/trunk actions. Ask instead if replacement of existing voice is denied.\n'
def encode(s,tokens):
    if getattr(encode,'source',None) is not tokens:
        encode.source=tokens
        encode.index={s:i for s,i in tokens}
        encode.regex=re.compile('|'.join(re.escape(k) for k,i in tokens))
    pieces=encode.regex.findall(s)
    if ''.join(pieces)!=s:raise ValueError('unencodable input')
    return [encode.index[k] for k in pieces]
def vocab():
    v=json.loads((ROOT / 'vocab.json').read_text())
    return v,sorted([(k,i) for i,k in enumerate(v) if i>=4],key=lambda x:-len(x[0]))
def parts(req):
    return [z.strip() for z in re.split(r'[.;!?\u2013\u2014]|\s--\s',req) if z.strip()]
def args(p,mask=False,swap_access=False):
    _,req,s,g=p.split('\n')
    state=json.loads(s.removeprefix('Current ports: '))
    allow={'Voice replacement: allowed.':'<allow>','Voice replacement: denied.':'<deny>'}[g]
    port={};num={}
    modes={x['port']:x['mode'] for x in state}
    def pk(k):
        if k not in port:
            mode=modes[k]
            i=int(mode=='trunk')+2*sum(modes[j]==mode for j in port)
            if swap_access and mode=='access':i=2-i
            port[k]='P'+str(i)
        return port[k]
    def nk(k):return num.setdefault(int(k),'N'+str(len(num)))
    def match(m):
        k=m[0];return '<'+(pk(k) if k.startswith('Gi') else nk(k))+'>'
    text=re.sub(r'Gi1/0/[0-9]+|\b[0-9]+\b',match,req)
    words=re.findall(r'<[PN][0-9]+>|[a-zA-Z]+',text)
    tags={'pc':'data','computer':'data','workstation':'data','data':'data','voice':'voice','phone':'voice','telephone':'voice','don':'not','not':'not','unchanged':'unchanged','everything':'all','anything':'all','any':'all','all':'all','cancel':'cancel'}
    fields=[]
    for segment in parts(text):
        start=len(fields)
        for chunk in re.split(r'[.,;!?]|\b(?:and|plus|or)\b',segment,flags=re.I):
            chunk_fields=[]
            for word in re.findall(r'<[PN][0-9]+>|[a-zA-Z]+',chunk):
                tag=word if word.startswith('<') else '<'+tags[word.lower()]+'>' if word.lower() in tags else None
                if tag and (tag not in ('<data>','<voice>') or chunk_fields[-1:]!=[tag]):chunk_fields.append(tag)
            if sum(f.startswith('<N') for f in chunk_fields)==1 and sum(f in ('<data>','<voice>') for f in chunk_fields)==1:
                for i in range(len(chunk_fields)-1):
                    if chunk_fields[i].startswith('<N') and chunk_fields[i+1] in ('<data>','<voice>'):
                        chunk_fields[i:i+2]=chunk_fields[i:i+2][::-1]
                        break
            fields.extend(chunk_fields)
        tokens=fields[start:]
        if mask:
            tokens=[f for f in tokens if f not in ('<not>','<all>','<cancel>','<unchanged>')]
        fields[start:]=tokens or ['<opaque>']
        fields.append('<clause>')
    text=''.join(fields)
    # This benchmark always supplies explicit interface and VLAN references.
    # Freeze request aliases before consulting current values.
    mentioned=set(port)
    def entry(x):
        k=pk(x['port'])
        s='<'+k+'><'+x['mode']+'><'+x['description']+'>'
        if x['port'] not in mentioned:return s+'<opaque>'
        if x['mode']=='access':
            for key in ('data','voice'):
                s+='<'+(num.get(x[key],'opaque') if key in x else 'none')+'>'
        else:
            s+=''.join(sorted('<'+num[v]+'>' for v in x['allowed'] if v in num))
        return s
    lines=[entry(x) for x in state]
    assert len(port)==4 and len(num)<=12
    return header+req.encode('utf8').decode('latin1')+'\n'+text+'\n'+''.join(sorted(lines))+allow,port,num
def actions(y):
    return ['ask'] if y==8 else [verb if y&bit else 'keep' for verb,bit in [('set',1),('set',2),('add',4)]]
def parse(s,p):
    try:
        a=json.loads(s)
        if type(a)!=list:return None,None
        act=next((y for y in range(9) if actions(y)==a[4:]),None)
        _,port,num=args(p);rev={v:k for k,v in {**num,**port}.items()}
        g=dict(zip(['port','link','d','v'],[rev[x] for x in a[:4]],strict=True))
        if g['port'] not in port or g['link'] not in port or g['d'] not in num or g['v'] not in num or g['port']==g['link'] or g['d']==g['v']:return None,act
        return g,act
    except (ValueError,KeyError,TypeError):return None,None

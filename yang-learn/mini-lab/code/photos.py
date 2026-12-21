"""A simulated camera catalog with synthetic identifiers only. No images or device access."""
from itertools import product
from pathlib import Path
import re,json,random,hashlib
from make import ROOT,canonical
ROLES=['target','protected','album','rating']
LEX=re.compile(r'IMG-\d+|"[A-Z]+-\d+"|\b\d+\b')
def spans(s):return list(LEX.finditer(s,s.index('Request: ')))
def schema():
    img={'type':'object','properties':{
        'albums':{'type':'array','uniqueItems':True,'items':{'type':'string','pattern':'^[A-Z]+-[0-9]+$'}},
        'stars':{'type':'integer','minimum':0,'maximum':5}},
        'required':['albums','stars'],'additionalProperties':False}
    return {'$schema':'https://json-schema.org/draft/2020-12/schema','type':'object',
            'patternProperties':{'^IMG-[0-9]+$':img},'minProperties':2,'maxProperties':2,'additionalProperties':False}
def generate(split,blocks,seed):
    R=random.Random(seed)
    nums=range(100,480) if split=='train' else range(510,945)
    limits=schema()['patternProperties']['^IMG-[0-9]+$']['properties']['stars']
    for i in range(blocks):
        a,b,h,k,z=R.sample(nums,5)
        t,p=f'IMG-{a}',f'IMG-{b}'
        album=f'TRIP-{h}'; original=f'FAMILY-{k}'
        rating=R.randrange(limits['minimum']+1,limits['maximum']+1)
        old=rating%5+1
        if split=='reworded':
            want=f'The selected photo is {t}.'; keep=f'Avoid any change to {p}.'
            set_album=f'Include it in "{album}".';stars=f'The score should be {rating} stars.'
        else:
            want=f'Organize {t}.';keep=f'Leave {p} alone.'
            set_album=f'Add to album "{album}".';stars=f'Set rating to {rating} stars.'
        port_order=['target','protected'] if i%2 else ['protected','target']
        field_order=['album','rating'] if i//2%2 else ['rating','album']
        phrases=dict(zip(ROLES,[want,keep,set_album,stars]))
        req=' '.join(phrases[x] for x in port_order); recipe=' '.join(phrases[x] for x in field_order)
        for j,(present,prev,allow) in enumerate(product([False,True],[0,old,rating],[False,True])):
            state={t:{'albums':[original]+[album]*int(present),'stars':prev},
                   p:{'albums':[f'WORK-{z}'],'stars':old}}
            policy='allowed' if allow else 'denied'
            query='State: '+canonical(state)+' Rating replacement: '+policy+'. Request: '+req+' Instructions: '+recipe
            needs=prev not in (0,rating)
            end=state if needs and not allow else {t:{'albums':[original,album],'stars':rating},p:state[p]}
            decision='ask' if needs and not allow else 'keep' if state==end else 'edit'
            roles=port_order+field_order
            assert [x.group().strip('"') for x in spans(query)]==[str(dict(zip(ROLES,[t,p,album,rating]))[key]) for key in roles]
            yield dict(id=f'{split}-photo-{i:02d}-{j:02d}',group=split,family='photo',state=state,
                target=t,protected=p,goals={'album':album,'rating':rating},allow=allow,prompt=query,
                request=req,instructions=recipe,roles=roles,conflicts=['rating'] if needs else [],decision=decision,expected=end)
def dataset():
    yield from generate('train',8,31145)
    yield from generate('familiar',4,61278)
    yield from generate('reworded',4,61278)
def load():
    return [json.loads(s) for s in (ROOT/'data/photos.jsonl').read_text().splitlines()]
def preview(state,allow,plan):
    mine,other,goals=plan['port'],plan['protected'],plan['goals']
    if set((mine,other))!=set(state) or mine==other or type(allow)!=bool:raise ValueError('inventory')
    rating,album=goals['rating'],goals['album']
    if type(rating)!=int or not 1<=rating<=5:raise ValueError('rating')
    now=state[mine]['stars']
    if now and rating!=now and not allow:
        return 'ask',state,f'May I change {mine} from {now} to {rating} stars? No changes proposed.'
    result={n:{'stars':v['stars'],'albums':list(v['albums'])} for n,v in state.items()}
    result[mine]['stars']=rating
    if album not in result[mine]['albums']:result[mine]['albums'].append(album)
    if result==state:return 'keep',state,f'{mine} is already in {album} with {rating} stars.'
    return 'edit',result,f'{mine} would be in {album} with {rating} stars. Existing album memberships stay intact.'
if __name__=='__main__':
    rows=list(dataset())
    assert len(set(x['prompt'] for x in rows))==len(rows)==192
    (ROOT/'data/photo-schema.json').write_text(json.dumps(schema(),indent=2)+'\n')
    (ROOT/'data/photos.jsonl').write_text(''.join(canonical(x)+'\n' for x in rows))
    print(len(rows))

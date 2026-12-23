"""This is a bounded access-port codec. Operator policy and inventory are explicit assumptions."""
import re,json
from make import ROOT
P='Cisco-IOS-XE-switch:'
N='Cisco-IOS-XE-native:native'
G='GigabitEthernet'
base='/native/interface/'+G+'/'
def mapping():
    raw=json.loads((ROOT/'data/paths.json').read_text())
    schema={v['path'][len(base):]:v['type'] for v in raw if v['path'].startswith(base)}
    fields={}
    for field,kind in [('data','access'),('voice','voice')]:
        suffix='switchport-config/switchport/'+kind+'/vlan/vlan'
        lo,hi=map(int,re.search(r'uint16 range (\d+)\.\.(\d+)',schema[suffix]).groups())
        fields[field]=([P+s for s in suffix.split('/')[2:]],lo,hi)
    assert schema['shutdown']=='empty' and schema['name'].startswith('string')
    return fields,int(schema['description'].split('..')[-1])
FIELDS,MAX_DESC=mapping()
def native(state):
    ports=[]
    for port in sorted(state):
        attrs=state[port]
        if not re.fullmatch(r'Gi1/0/(?:[1-9]|[1-3][0-9]|4[0-8])',port):raise ValueError('port')
        if not set(attrs)<={'data','voice','enabled','description'}:raise ValueError('field')
        if type(attrs.get('enabled'))!=bool:raise ValueError('admin')
        sw={P+'mode':{P+'access':{}}}
        row={'name':port[2:],'switchport-config':{'switchport':sw}}
        if 'description' in attrs:
            if type(attrs['description'])!=str or len(attrs['description'])>MAX_DESC:raise ValueError('description')
            row['description']=attrs['description']
        if not attrs['enabled']:row['shutdown']=[None]
        for k,(path,low,high) in FIELDS.items():
            if k not in attrs:continue
            val=attrs[k]
            if type(val)!=int or not low<=val<=high or 1002<=val<=1005:raise ValueError('vlan')
            node=sw
            for part in path[:-1]:node=node.setdefault(part,{})
            node[path[-1]]=val
        ports.append(row)
    return {N:{'interface':{G:ports}}}
def project(tree):
    out={}
    for row in tree[N]['interface'][G]:
        attrs={'enabled':'shutdown' not in row}
        if 'description' in row:attrs['description']=row['description']
        sw=row['switchport-config']['switchport']
        for k,(path,_,_) in FIELDS.items():
            if path[0] in sw:attrs[k]=sw[path[0]][path[1]][path[2]]
        out['Gi'+row['name']]=attrs
    if native(out)!=tree:raise ValueError('lossy projection')
    return out

from common import Task,tag,experiment
from make import ROLES,spans,load
from project import native,project

def binding(prompt,tags):
    pairs=list(zip(spans(prompt),tags))
    if len(set(tags))!=len(tags) or len(pairs)!=len(tags):raise ValueError('duplicate')
    g={}
    for m,label in pairs:
        lit=m.group()
        if label in ('target','protected'):
            if not lit.startswith('Gi'):raise ValueError('port role')
            g[label]=lit
        elif label in ('data','voice'):
            if not lit.isdigit():raise ValueError('number role')
            g[label]=int(lit)
        elif label=='description':
            if not lit.startswith('"'):raise ValueError('label role')
            g[label]=lit[1:-1]
        elif label in ('enable','disable'):
            if lit.lower()!=label:raise ValueError('action role')
            g['enabled']=label=='enable'
        else:raise ValueError('unknown')
    return {'port':g.pop('target'),'protected':g.pop('protected'),'goals':g}

def compile_preview(state,allow,plan):
    t,p,goals=plan['port'],plan['protected'],plan['goals']
    if t==p or set([t,p])!=set(state) or type(allow)!=bool:raise ValueError('inventory')
    if set(goals) not in ({'data','voice'},{'enabled','description'},{'enabled','description','data','voice'}):
        raise ValueError('shape')
    new={k:dict(v) for k,v in state.items()}
    changes={};conflicts=[]
    for k,value in goals.items():
        if state[t].get(k)==value:continue
        if k in {'voice','description'} and k in state[t]:conflicts.append(k)
        changes[k]=value
    if conflicts and not allow:
        prompt='May I replace '+', '.join(f"{k} {state[t][k]} with {changes[k]}" for k in sorted(conflicts))+' on '+t+'? No changes proposed.'
        return 'ask',state,prompt
    if not changes:return 'keep',state,f'{t} already meets the supplied instructions.'
    new[t].update(changes)
    after=project(native(new))
    assert after[p]==state[p]
    fields=[]
    for k,v in sorted(changes.items()):
        if k=='enabled':fields.append('enable the port' if v else 'disable the port')
        elif k=='description':fields.append('set the description to '+v)
        else:fields.append('set the '+k+' VLAN to '+str(v))
    return 'edit',after,'On '+t+', '+', '.join(fields)+'. Leave '+p+' unchanged. Preview only.'


def kind(raw):
    v=raw.lower()
    return 'port' if v.startswith('gi') else 'id' if v.isdigit() else 'title' if v.startswith('"') else v

SPEC=Task(tuple(ROLES),spans,kind,
          dict(port=('target','protected'),id=('data','voice'),title=('description',),enable=('enable',),disable=('disable',)),
          binding,compile_preview)
def tagged(prompt,z,weights,method):return tag(SPEC,prompt,z,weights,method)
if __name__=='__main__':experiment(SPEC,load())

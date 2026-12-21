from common import Task,experiment
from photos import ROLES,spans,load,preview

def kind(raw):
    return 'file' if raw.startswith('IMG') else 'album' if raw.startswith('"') else 'stars'
def binding(prompt,tags):
    pairs=list(zip(spans(prompt),tags))
    if sorted(tags)!=sorted(ROLES):raise ValueError('missing role')
    g={k:m.group() for m,k in pairs}
    if not g['album'].startswith('"') or not g['rating'].isdigit():raise ValueError('type')
    return dict(port=g['target'],protected=g['protected'],goals=dict(album=g['album'][1:-1],rating=int(g['rating'])))
SPEC=Task(tuple(ROLES),spans,kind,
          dict(file=('target','protected'),album=('album',),stars=('rating',)),
          binding,preview,'photo_')
if __name__=='__main__':experiment(SPEC,load())

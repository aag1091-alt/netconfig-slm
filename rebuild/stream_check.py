"""Low-memory second run. Reuse scoring logic, change only how records are read."""
import sys,importlib.util,json
from pathlib import Path
P=Path('build').resolve()
sys.path.insert(0,str(P/'coverage'))
import generate_coverage as g
class Stream:
    def __init__(self,root,k):
        self.files=g.split_files_for(root,k)
        self.rows=sum(sum(bool(line.strip()) for line in f.open('rb')) for f in self.files)
    def __iter__(self):
        for p in self.files:
            with open(p,'rb') as r:
                for line in r:
                    if line.strip():yield json.loads(line)
    def __len__(self):return self.rows
g.load_records=lambda root:{s:Stream(root,s) for s in g.SPLITS}
if __name__=='__main__':
    sys.argv=['generate_coverage.py','--repo',str(P),'--bundle','bundle','--out','direct.json','--no-timestamp']
    raise SystemExit(g.main())

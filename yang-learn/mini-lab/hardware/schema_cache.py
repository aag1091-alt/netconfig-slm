"""Time Yangson loading against restoring the same parsed model. Usage: schema_cache.py MINI_LAB YANG_DIR"""
import sys,time,pickle,json
from copy import deepcopy
ROOT=sys.argv[1]; YANG=sys.argv[2]; sys.setrecursionlimit(100000)
from yangson.datamodel import DataModel
t=time.perf_counter(); dm=DataModel.from_file(ROOT+'/data/scoped-library.json',mod_path=[YANG]); t1=time.perf_counter()-t
print('load %.2fs'%t1)
t=time.perf_counter(); blob=pickle.dumps(dm,protocol=pickle.HIGHEST_PROTOCOL); print('pickle %.2fs size %.1f MB'%(time.perf_counter()-t,len(blob)/1e6))
t=time.perf_counter(); dm2=pickle.loads(blob); print('unpickle %.2fs'%(time.perf_counter()-t))
# validate a sample instance with both
sys.path.insert(0,ROOT+'/code')
import make
from project import native
r=[r for r in make.load() if r['group']!='train'][0]
inst=native(r['state'])
for name,d in [('orig',dm),('cached',dm2)]:
    t=time.perf_counter(); d.from_raw(deepcopy(inst)).validate(); print(name,'validate ok %.3fs'%(time.perf_counter()-t))

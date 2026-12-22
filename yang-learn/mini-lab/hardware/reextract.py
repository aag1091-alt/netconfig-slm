"""Re-extract every frozen feature file on this machine into data/jet_*.npz (disposable copy)."""
import sys,json,time
from pathlib import Path
ROOT=Path(sys.argv[1]); sys.path.insert(0,str(ROOT/'code'))
exe,model,tok=map(Path,sys.argv[2:5])
import make,photos,variety,stress
from extract import extract
jobs=[('jet_',make.load,make.spans),('jet_photo_',photos.load,photos.spans),
      ('jet_net_varied_',lambda:variety.varied(make),make.spans),('jet_photo_varied_',lambda:variety.varied(photos),photos.spans),
      ('jet_net_stress_',lambda:stress.render(make),make.spans),('jet_photo_stress_',lambda:stress.render(photos),photos.spans)]
for pref,loader,loc in jobs:
    t=time.time(); extract(exe,model,tok,loader=loader,locator=loc,prefix=pref); print('DONE',pref,round(time.time()-t,1),flush=True)

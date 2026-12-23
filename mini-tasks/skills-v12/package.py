from pathlib import Path as P
import hashlib,sys,shutil,json
from prepare import sha
from specialize import TARGETS
import zipfile

target=P('release')
for f in P('runner').iterdir():
    if f.suffix in ('.json','.py') and f.name!='mini-index.json':
        shutil.copyfile(f,target/f.name)
p=target/'engine.py'
s=p.read_text('utf8')
s=s[:s.index('        self.cfg=')]+'''        key=catalog['current'].get(build,build)
        self.folder=folder/key
        for name,h in catalog['runtime'].items():
            if digest(folder/name)!=h:raise ValueError('runtime mismatch')
        if digest(self.folder/'model.json')!=catalog['models'][key]:
            raise ValueError('model manifest mismatch')
        cfg=self.cfg=json.loads((self.folder/'model.json').read_bytes())
        if key!=cfg['key'] or digest(self.folder/'base.safetensors')!=cfg['base']:
            raise ValueError('base mismatch')
        torch.set_num_threads(2)
        self.base=Mini(cfg['vocab'],*cfg['shape'],cfg['ctx'])
        self.base.load_state_dict(load_file(str(self.folder/'base.safetensors')))
        self.base.eval().requires_grad_(False)
        if not all(v.isfinite().all() for v in self.base.parameters()):raise ValueError('nonfinite base')
        self.loaded={}
        self.pick=lru_cache(maxsize=4096)(self._pick)

    def load_skill(self,name):
        if name not in self.cfg['skills']:raise KeyError(name)
        if name not in self.loaded:
            file=self.folder/(name+'.safetensors')
            if digest(file)!=self.cfg['skills'][name]['sha256']:
                raise ValueError('skill checksum mismatch')
            model=Skill(self.base,self.cfg['shape'][0],self.cfg['rank'])
            model.tune.load_state_dict(load_file(str(file)))
            if not all(t.isfinite().all() for t in model.tune.parameters()):raise ValueError('invalid skill')
            self.loaded[name]=model.eval()
        return self.loaded[name]

    def unload_skill(self,name):
        self.pick.cache_clear()
        self.loaded.pop(name,None)

    @torch.inference_mode()
    def _pick(self,ids,task):
        from language import W
        def choose(name):
            scores=self.load_skill(name)(batch([ids]))[0]
            if not scores.isfinite().all():raise ValueError('nonfinite logits')
            return LABELS[int(scores[:7].argmax())] if task=='policy' else LABELS[7+int(scores[7:].argmax())]
        if task=='policy':
            return choose('paths' if W['num'] in ids else 'waypoint' if ids.count(W['site'])>1 else 'permission')
        # The domain is known, the requested outcome is not. Each specialist
        # tests its own decision with the original four-way label space.
        for name,positive in [('cancellation','cancel'),('protection','preserve'),('clarification','clarify')]:
            if choose(name)==positive:return positive
        return 'edit'

'''+s[s.index('    @torch.inference_mode()\n    def respond'):]
s=s.replace('generate(self.net.base,','generate(self.base,')
p.write_bytes(s.encode())
catalog={'current':{},'models':{},'runtime':{f.name:sha(f) for f in target.iterdir() if f.is_file() and f.name!='mini-index.json'}}
for folder in sorted(target.glob('12-*')):
    f=folder/'model.json'
    if not f.exists():continue
    model=json.loads(f.read_bytes())
    assert set(model['skills'])==set(TARGETS)
    catalog['current'][folder.name[3:]]=folder.name
    catalog['models'][folder.name]=sha(f)
(target/'mini-index.json').write_bytes((json.dumps(catalog,indent=2)+'\n').encode())
with zipfile.ZipFile('mini-runner-v12.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for file in sorted(target.iterdir()):
        if file.is_file():z.write(file,file.name)
print('available',list(catalog['models']))

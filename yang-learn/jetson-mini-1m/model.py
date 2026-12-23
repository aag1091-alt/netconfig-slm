import torch,math
from torch import nn
class Block(nn.Module):
    def __init__(self,d,h):
        super().__init__()
        self.n=nn.LayerNorm(d);self.qkv=nn.Linear(d,d*3);self.proj=nn.Linear(d,d)
        self.ff=nn.Sequential(nn.LayerNorm(d),nn.Linear(d,h),nn.GELU(),nn.Linear(h,d))
    def forward(self,x,mask):
        b,t,d=x.shape
        q,k,v=[a.reshape(b,t,4,d//4).transpose(1,2) for a in self.qkv(self.n(x)).chunk(3,-1)]
        w=((q@k.transpose(-1,-2))/math.sqrt(d//4)+mask).softmax(-1)
        x=x+self.proj((w@v).transpose(1,2).reshape(b,t,d))
        return x+self.ff(x)
class Mini(nn.Module):
    def __init__(self,v=168,d=96,h=408,layers=4,ctx=192):
        super().__init__()
        self.emb=nn.Embedding(v,d)
        self.blocks=nn.ModuleList(Block(d,h) for _ in range(layers))
        self.norm=nn.LayerNorm(d)
        pos=torch.arange(ctx)
        distance=(pos[:,None]-pos[None,:]).float()
        bias=-torch.tensor([.25,.0625,.015625,.00390625]).view(1,4,1,1)*distance
        self.register_buffer('mask',bias.masked_fill(distance<0,-10000.),persistent=False)
        for m in self.modules():
            if isinstance(m,(nn.Linear,nn.Embedding)):
                nn.init.normal_(m.weight,std=.02)
                if isinstance(m,nn.Linear):nn.init.zeros_(m.bias)
    def forward(self,ids):
        n=ids.shape[1]
        x=self.emb(ids)
        for layer in self.blocks:x=layer(x,self.mask[:,:,:n,:n])
        return self.norm(x)@self.emb.weight.T

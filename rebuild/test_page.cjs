const fs=require('node:fs'), vm=require('node:vm'), path=require('node:path'), assert=require('node:assert/strict');
const base=process.argv[2]||path.join(__dirname,'..');
const read=name=>fs.readFileSync(path.join(base,name),'utf8');
class Elem{
  constructor(tag){this.tag=tag;this.style={};this.dataset={};this.events={};this.children=[];}
  replaceChildren(...kids){this.children=kids;}
  setAttribute(k,v){this[k]=v;}
  append(...kids){this.children.push(...kids);}
  addEventListener(k,fn){this.events[k]=fn;}
}
async function check(version){
  const html=read(version===371?'v371.html':'index.html');
  assert(html.includes('data-version="'+version+'"'));
  for(const suffix of ['v371.html','./','app.js?v=372','style.css?v=372','/gh-pages/rebuild']) assert(html.includes(suffix));
  const ids=Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],new Elem(m[1])]));
  const document={body:{dataset:{version:String(version)}},getElementById:id=>ids[id], createElement:tag=>new Elem(tag),createTextNode:t=>t};
  const fetch=async url=>({ok:true,json:async()=>JSON.parse(read(url.split('?')[0]))});
  const ctx=vm.createContext({document,fetch,setTimeout,clearTimeout});
  await vm.runInContext(read('app.js'),ctx);
  const {state,leafCovered,leafVisible,doSearch,evidenceDetail,declarations}=vm.runInContext('({state,leafCovered,leafVisible,doSearch,evidenceDetail,declarations})',ctx);
  const change=(id,value)=>ids[id].events.change({target:{value,checked:value}});
  assert.equal(ids.headline.children[4].children[0].textContent,'160/217 · 73.7%');
  const leaves=state.leafIndex.filter(x=>!(x.leaf[1]&2));
  assert.equal(leaves.length,154052);
  assert.equal(state.leafIndex.length-leaves.length,33627);
  for(const [overlay,n] of Object.entries({train:version===371?72798:154052,corpus:version===371?75334:154052,dev:5236,test:16,benchmark:29,held_out:9003})){
    change('overlay',overlay);
    assert.equal(leaves.filter(x=>leafCovered(x.leaf)).length,n);
    change('view','uncovered');
    assert.equal(leaves.filter(x=>leafVisible(x.leaf)).length,154052-n);
    assert.equal(ids.tree.children[0].textContent==='No paths match the current filters.',n===154052);
    change('view','all');
  }
  change('overlay','train');
  const excluded=state.leafIndex.find(x=>x.leaf[1]&2);
  assert(!leafVisible(excluded.leaf));
  change('show-excluded',true);
  assert(leafVisible(excluded.leaf));
  change('show-excluded',false);
  doSearch('port-security');assert(ids['search-results'].children[1].children.length);
  if(version===372){
    const unique=new Set();let links=0;
    for(const {path:p,leaf} of leaves){
      const id=leaf[7]?.train?.ids?.[0];
      if(!id?.startsWith('V372-PM-'))continue;
      const defs=declarations.rows[Number(id.slice(8))-1];
      unique.add(id);
      const detail=evidenceDetail(p,leaf);
      const anchors=detail.children[1].children.flatMap(c=>c.children).filter(a=>a.href?.includes('/YangModels/'));
      assert.equal(anchors.length,defs.length);
      for(const [i,[f,l]] of defs.entries()){
        assert.equal(anchors[i].href,'https://github.com/YangModels/yang/blob/9c23db975096b67843858128f37947a0c30a2d45/vendor/cisco/xe/2621/'+encodeURIComponent(declarations.files[f])+'#L'+l);
        links++;
      }
    }
    assert.equal(unique.size,81254);assert.equal(links,81376);
  }
  console.log(version,ids.headline.children.slice(1,3).map(c=>c.children[0].textContent),'passed');
}
(async()=>{await check(371);await check(372);})().catch(e=>{console.error(e.message,e.stack.slice(-500));process.exitCode=1;});

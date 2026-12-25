from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,seen=dict(op=1))))
for i in range(9):
    f.ev('i=>T_.loadStage(T_.FOES[i],{})',i); f.g.wait_for_timeout(300); f.run(.3)
    print(f.ev("()=>{const V=T_.G.V,m=V.a.c.mesh,g=m.geometry;const ks=Object.keys(g.attributes);let sub=V.a.c.sub?Object.keys(V.a.c.sub):0;return JSON.stringify({id:V.d.id,n:g.attributes.position.count,t:g.index.count/3,ks,groups:g.groups.length,ck:Object.keys(V.a.c),sub,kids:V.a.c.root.children.map(x=>x.type+':'+x.name).slice(0,12)})}"))
f.close()

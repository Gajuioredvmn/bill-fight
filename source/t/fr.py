from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,seen=dict(op=1))),quiet=True)
for i in range(9):
    f.ev('i=>T_.loadStage(T_.FOES[i],{})',i); f.g.wait_for_timeout(300)
    print(i,f.ev("()=>{const V=T_.G.V,q=r=>JSON.stringify({f:r.fr.L.f.map(x=>x.map(y=>+(y*1000).toFixed(0))),p:+(r.fr.L.p*1000).toFixed(0)});return q(V.a.r)+' 前臂 '+V.a.AR.L.map(x=>+(x*1000).toFixed(0))+(V.d.id==='ade'?' 我 '+q(V.m.r)+V.m.AR.L.map(x=>+(x*1000).toFixed(0)):'')}"))
f.close()

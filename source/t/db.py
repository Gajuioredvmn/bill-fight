from flow import *
import pen,json,numpy as np,base64,collections
f=Flow(412,762,save=json.dumps(dict(prog=9,seen=dict(op=1)))); 
for i in (1,2,4):
    f.ev('i=>T_.loadStage(T_.FOES[i],{})',i); f.g.wait_for_timeout(500)
    f.ev("()=>{T_.G.stub={E:{st:'act',act:'ready',t:0,dur:99},As:[],bar:50}}"); f.run(1.5)
    D=f.ev(pen.DUMP); o=D['ch']['他']; P=pen.f32(o['P'])
    if 'D' in o: pen.CH[o['id']+'d']=(np.frombuffer(base64.b64decode(o['D']),'u1'),o['bones'])
    dom,bn=pen.CH[o['id']+'d']; m=[(bn[dom[j]],round(P[j,1]*1000,1)) for j in range(len(P)) if ('finger' in bn[dom[j]] or 'wrist' in bn[dom[j]] or 'metac' in bn[dom[j]])]
    c={}; [c.__setitem__(b,min(c.get(b,99),y)) for b,y in m]; print(i,sorted(c.items(),key=lambda x:x[1])[:8])
    print(f.ev("()=>{const a=T_.G.V.a,o={};for(const s of'LR')o[s]=a.r.pts(s).map(p=>+((p.y+a.root.position.y)*1000).toFixed(0)).join(' ');return JSON.stringify(o)}"))
f.close()

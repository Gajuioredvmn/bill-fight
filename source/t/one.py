from flow import *
import json
i=int(sys.argv[1])
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{run:async p=>{await p.sig();await p.wait(9)}})})()}",i); f.g.wait_for_timeout(1500)
for k in range(8):
    f.run(.12,1/60); f.snap(str(k)); print(f.ev("()=>{const a=T_.G.V.a;return ['L','R'].map(s=>s+' '+a.h[s].P.toArray().map(v=>v.toFixed(2))+' t '+a.h[s].tP.toArray().map(v=>v.toFixed(2))+' '+a.h[s].pose).join(' | ')+' sgT '+a.sgT}"))
f.save(sys.argv[2],8,.6); f.close()

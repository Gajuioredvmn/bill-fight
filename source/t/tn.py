from flow import *
import json
from clipg import CJS
DT=float(sys.argv[5]) if len(sys.argv)>5 else .1
i=int(sys.argv[1]); st=float(sys.argv[2]); en=float(sys.argv[3]); pat=sys.argv[4].split(',')
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{});window.RES=1})()}",i); f.g.wait_for_timeout(1500); t=0; n=0
while t<st: f.run(1); t+=1; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
while t<en:
    f.run(DT,1/60); t+=DT; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if f.ev("()=>!!window.RES"): break
    x=[q for q in f.ev(CJS) if any(p in q for p in pat)]
    if x:
        n+=1; print(f'{t:.1f}',x[:3])
        if len(f.fr)<16: f.snap(f'{t:.1f} '+x[0].split('碰')[-1][:16]); f.fr[-1]=f.fr[-1].crop((0,240,390,760))
print('共',n); f.save('b2.jpg',8,.6) if f.fr else 0; f.close()

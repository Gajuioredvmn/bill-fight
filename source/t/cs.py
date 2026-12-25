from flow import *
import json
from clipg import CJS
i=int(sys.argv[1]); st=float(sys.argv[2]); en=float(sys.argv[3]); out=sys.argv[4]
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();await T_.stage(d,{});window.RES=1})()}",i); f.g.wait_for_timeout(1800); t=0
while t<st: f.run(1); t+=1; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
while t<en and len(f.fr)<24:
    f.run(.2,1/60); t+=.2; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if f.ev("()=>!!window.RES"): break
    x=[q for q in f.ev(CJS) if '身體' in q or '桌面' in q]
    if x: f.snap(f'{t:.1f} '+' '.join(q.split(' ',1)[1][:9] for q in x[:2]))
f.save(out,8,.6) if f.fr else print('沒有穿模畫面'); f.close()

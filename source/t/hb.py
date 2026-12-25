from flow import *
import json
for i in range(9):
    f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,seen=dict(op=1))),quiet=True); f.g.wait_for_timeout(100)
    f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{from:1})})()}",i); f.g.wait_for_timeout(1200); f.run(1)
    print(i,f.ev("()=>{const a=(T_.V||T_.G.V).a,B=a.r.B,o={};for(const k in B)if(/head|eye|jaw|neck/.test(k)&&o[k]===undefined){const p=B[k].getWorldPosition(a.pos.clone());o[k]=[+p.y.toFixed(3),+p.z.toFixed(3)]}return JSON.stringify(o)}")[:330]); f.close()

from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});await T_.stage(d,{run:async p=>{await T_.ACTM.wheel(p,{win:2,t:9,crazy:0,cd:9,slam:1})}})})()}",5); f.g.wait_for_timeout(1300)
n=0
for k in range(400):
    f.run(1/30,1/30)
    if f.ev("()=>{const g=T_.G.V.g;let h=0;g.traverse(q=>{if(q.userData.h>0)h=1});return h}"):
        n+=1
        if n<17: f.snap(str(k)); f.fr[-1]=f.fr[-1].crop((0,420,390,760))
        else: break
f.save('b.jpg',4,1); f.close()

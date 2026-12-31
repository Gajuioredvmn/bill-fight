# 阿姨的跑步：背面（遊戲鏡頭）一排、斜後面一排，加上手碰身體幾公分
from flow import *
import json,pen
f=Flow(300,560,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
W={}
for cam in(0,1):
    f.ev("()=>{document.querySelector('#title')?.remove();const d=T_.FOES[2];(async()=>{await T_.loadStage(d,{pals:true});T_.G.hud.show();await T_.stage(d,{run:async p=>{window.PP=p;await T_.MICRO.yi[0].f(p)}})})()}"); f.g.wait_for_timeout(1500); f.run(.9,1/60)
    if cam: f.ev("()=>{const c=T_.G.V;window.CC=1}")
    for k in range(12):
        if cam: f.ev("()=>{const q=T_.G.V.a.pos,V3=q.constructor;PP.cam=null;const v=(x,y,z)=>new V3(x,y,z);T_.St.camCut(v(q.x+.55,q.y-.1,q.z+.95),v(q.x,q.y-.12,q.z),52)}")
        f.run(.07-1/60 if 1 else 0,1/60)
        for r in pen.check(f):
            q=(r[1],r[2]); W[q]=max(W.get(q,0),r[0])
        f.snap(f'{k}')
    f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.5); f.g.wait_for_timeout(300)
    if not cam: pass
print(sorted(W.items(),key=lambda x:-x[1])[:8]); f.save('/tmp/run.jpg',12,.62); f.close()

# 工讀生在每一關的樣子
from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
for i in (0,2,7,8):
    f.ev("i=>{document.querySelector('#title')?.remove();const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.hide()})()}",i); f.g.wait_for_timeout(2500); f.run(1.5)
    f.ev("()=>{const V=T_.G.V,q=V.k.pos,W=q.constructor,v=(x,y,z)=>new W(x,y,z),s=Math.sin(V.k.yaw),c=Math.cos(V.k.yaw);T_.St.camCut(v(q.x+s*.85,q.y+.42,q.z+c*.85),v(q.x,q.y+.30,q.z),42);V.a.g.visible=false}"); f.run(.05); f.snap(str(i))
    f.ev("()=>{T_.G.V.a.g.visible=true}")
f.save('/tmp/kv.jpg',4,1); f.close()

from flow import *
import json
from clipg import CJS
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[0];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();T_.stage(d,{run:async p=>{await p.slaps(['lace'],{});await p.wait(5)}})})()}"); f.g.wait_for_timeout(1300); up=0
for k in range(400):
    f.run(1/30,1/30); s=f.ev("()=>{const q=T_.G.f,a=T_.G.V.a,h=a.h;return [q.S?.ph||q.E?.st,a.pos.toArray().map(v=>+v.toFixed(2)),h.R.P.toArray().map(v=>+v.toFixed(2)),h.R.tP.toArray().map(v=>+v.toFixed(2)),h.L.P.toArray().map(v=>+v.toFixed(2)),q.E?.st+':'+(q.E?.act||'')]}")
    if s[0]=='up' or up:
        up+=1; c=[x for x in f.ev(CJS) if '身體' in x]; print(up,s,c[:2])
        if up%3==1: f.snap(str(up)); f.fr[-1]=f.fr[-1].crop((0,60,390,640))
        if up>30: break
f.save('b2.jpg',6,.8); f.close()

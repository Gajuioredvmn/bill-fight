from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});await T_.stage(d,{run:async p=>{const V=T_.G.V;V.a.noemo=1;p.pose('ready');await p.wait(99)}})})()}",5); f.g.wait_for_timeout(1300); f.run(.3)
f.ev("()=>T_.G.V.a.emote('rage',3)"); f.run(.5,1/60); print(f.ev("()=>JSON.stringify([T_.G.V.a.F,T_.G.V.a.cur,T_.G.V.a.st])")); f.close()

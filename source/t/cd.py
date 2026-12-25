from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=0;const d=T_.FOES[7];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();window.P=T_.stage(d,{run:async p=>{const c=p.card.bind(p);window.CL=[];p.card=async(...a)=>{const t=p.time;await c(...a);CL.push([a[0],+(p.time-t).toFixed(2)])};await p.sig();await p.card('一','x','tap');await p.talk(1);p.lamp(1);await p.card('二','y','tap');await p.ultc('怎麼','tap');p.lamp(2);await p.card('三','y','tap')}})})()}"); f.g.wait_for_timeout(1300)
for k in range(40): f.run(.5,1/60); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
print(f.ev("()=>JSON.stringify(CL)")); f.close()

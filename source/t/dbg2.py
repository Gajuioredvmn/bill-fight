from flow import *
import json
f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=2,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();const r=await T_.stage(d,{});window.RES=r.r})()}",6); f.g.wait_for_timeout(1500)
last=''
for k in range(60):
    f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    s=f.ev("()=>{const f=T_.G.f;return JSON.stringify([!!f.play,T_.G.live,f.bar|0,f.T?.size,!!f.inp,f.busy,f.over,[...document.querySelectorAll('.vb')].map(e=>e.innerText),window.RES,f.time,f.cam?.length,T_.G.V.m.mode,T_.G.V.m.hh])}")
    if s!=last: print(k*2,s); last=s
f.close()

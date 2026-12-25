from flow import *
import json
i=int(sys.argv[1]);diff=int(sys.argv[2]);T=int(sys.argv[3])
f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=diff,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const r=await T_.stage(d,{});window.RES=r.r})()}",i); f.g.wait_for_timeout(1500)
for k in range(T//2):
    f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if f.ev("()=>window.RES"): break
    if k%4==3: print(k*2,f.ev("()=>{const f=T_.G.f;return JSON.stringify([!!f.play,f.bar|0,f.E,f.As?.length,f.q,f.sR,f.over,f.pause,document.querySelector('#goal')?.innerText,f.S&&Object.keys(f.S).length<20?f.S:0,[...document.querySelectorAll('.vb')].map(e=>e.innerText)]).slice(0,420)}"))
print(f.ev("()=>{const G=T_.G,f=G.f,m=G.V.m;const o={};for(const k in m){const v=m[k];if(v===null||typeof v!==\"object\")o[k]=typeof v===\"function\"?\"fn\":v}return JSON.stringify([f.busy,!!f.inp,f.T.size,f.time,o,G.live,G.V.slow,G.V.slowT,G.V.fr])}"));f.close()

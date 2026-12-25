from flow import *
import json
f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("()=>{T_.br=.46;T_.bv=.6;T_.be=.22;T_.bs=.095;T_.bh=1;T_.bot=1;document.querySelector('#title')?.remove();window.LOG=[];const d=T_.FOES[3];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();T_.stage(d,{})})()}"); f.g.wait_for_timeout(1300)
f.run(.1)
f.ev("()=>{const p=T_.G.f,w=p.word.bind(p),b=p.bad.bind(p),g=p.good.bind(p);p.word=(t,...a)=>{LOG.push(p.time.toFixed(1)+t);w(t,...a)};p.bad=n=>{LOG.push('壞'+n+' '+(p.bar|0));b(n)}}")
for k in range(22): f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
print(' '.join(f.ev("()=>LOG"))); f.close()

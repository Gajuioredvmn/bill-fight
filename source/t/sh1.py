from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,learned=['ade'],load=[],seen=dict(op=1,tut=1,cd={}))),quiet=True)
f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;T_.br=.3;T_.bv=1;T_.be=.1;T_.bs=.06;T_.bh=1}")
for i,ts in [(5,[14,17,21,24]),(8,[14,21,24,27,30]),(6,[]),(4,[16,20]),(1,[15,18,22])]:
    f.ev("i=>{window.R_=null;T_.G.f=null;document.querySelectorAll('.scr').forEach(e=>e.remove());T_.playStage(i)}",i); f.g.wait_for_timeout(1800); t=0
    for q in ts: f.run(q-t); t=q; f.snap(f'{i} {q}s')
    if i in(6,4): f.run(16 if i==6 else 2); f.ev("()=>{const f=T_.G.f;if(!f)return;f.bar=.1;f.mv(-9);f.check?.()}"); f.run(.9); f.snap('輸'); f.run(8); f.snap('輸2')
f.save('/tmp/s1b.jpg',cols=7,sc=.7); f.close()

from flow import *
import json
sv=dict(prog=9,best={k:'A' for k in('ade','qi','yi','jiu','lin','hao','bo','ma','nv')},learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['ade','jiu'],seen=dict(op=1,tut=1),end=1)
f=Flow(save=json.dumps(sv)); f.g.wait_for_timeout(300)
f.ev("()=>{document.querySelector('#title').remove();T_.epilogue().then(r=>window.R_=1)}"); f.g.wait_for_timeout(2500); f.run(3); f.g.wait_for_timeout(900); f.run(1.0); f.snap('e1'); f.run(3.6); f.snap('e2')
for n,k in enumerate(['ade','jiu','hao','bo','ma']):
    f.ev("k=>{const b=document.querySelector(`.item[data-k=${k}]`);b&&b.click()}",k); f.run(1.0); f.snap(k); f.run(1.7); f.snap(k+' 回嘴'); f.run(2.2)
f.run(1.5); f.snap('撲滿'); f.run(2.6); f.snap('放手'); f.ev("()=>document.querySelector('.plank.y')?.click()"); f.run(1.5); f.snap('長大'); f.run(2.6); f.snap('收錢'); f.run(3.4); f.snap('劇終')
f.save('a.jpg',9,.62); f.close()

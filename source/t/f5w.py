from flow import *
import json
sv=dict(prog=9,best={k:'A' for k in('ade','qi','yi','jiu','lin','hao','bo','ma','nv')},learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['ade','jiu'],seen=dict(op=1,tut=1),end=0)
f=Flow(save=json.dumps(sv),w=1000,h=460); f.g.wait_for_timeout(300)
f.ev("()=>{document.querySelector('#title').remove();T_.sv.learned=['ade'];T_.ending().then(r=>window.R_=1)}"); f.g.wait_for_timeout(500); f.run(.3); f.snap('1')
f.run(3); f.snap('2'); f.run(2.6); f.snap('3'); f.run(2.4); f.g.wait_for_timeout(4500); f.run(1); f.g.wait_for_timeout(2500); f.run(1); f.g.wait_for_timeout(800); f.run(.6); f.snap('衝進來')
for i in range(12): f.run(1.3); f.snap('c%d'%i)
for i in range(6): f.run(1.8); f.snap('d%d'%i)
f.save('a.jpg',7,.7); f.close()

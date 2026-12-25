from flow import *
import json
f=Flow(save=json.dumps(dict(prog=9,end=1,best={k:'A' for k in('ade','qi','yi','jiu','lin','hao','bo','ma','nv')},learned=['ade','ma'],load=['ade','ma'],seen=dict(op=1,tut=1)))); f.tap('#title .gear'); f.tap('#st .hw'); f.g.wait_for_timeout(400); f.snap('怎麼搶'); f.tap('#hw .a'); f.tap('#st .a'); f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.6); f.snap('全清看板')
f.ev("()=>{document.querySelector('#wall').remove();T_.playStage(8)}"); f.g.wait_for_timeout(2500); f.run(1.2); f.snap('預告'); f.run(2.5); f.snap('預告2')
for i in range(3): f.g.mouse.click(200,300); f.g.wait_for_timeout(150); f.run(.2)
f.run(3); f.ev("()=>{T_.G.f.bar=99.9;T_.G.f.mv(5,'pay');T_.G.f.check()}"); f.run(3.2); f.snap('對決'); f.g.wait_for_timeout(300); f.ev("()=>document.querySelector('.rep').click()"); f.run(1.6); f.snap('回嘴')
f.save('b.jpg',6,.7); f.close()

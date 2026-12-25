from flow import *
import json
sv=json.dumps(dict(prog=9,end=1,best={k:'A' for k in('ade','qi','yi','jiu','lin','hao','bo','ma','nv')},learned=['ade','ma'],load=['ade','ma'],seen=dict(op=1,tut=1)))
f=Flow(save=sv)
for i in range(9):
    f.ev("i=>{document.querySelector('#title')?.remove();document.querySelector('#wall')?.remove();T_.playStage(i)}",i); f.g.wait_for_timeout(1800); f.run(1.0); f.snap(f'{i} 預告'); f.run(2.6); f.snap(f'{i} 預告2')
    for k in range(5): f.g.mouse.click(200,300); f.g.wait_for_timeout(120); f.run(.25)
    f.run(1.6); f.snap(f'{i} 開打')
    f.ev("()=>{T_.G.live=0;T_.G.f&&(T_.G.f.over='x');document.querySelectorAll('.scr').forEach(e=>e.remove())}"); f.ev("()=>location.reload()"); f.g.wait_for_timeout(1500); f.g.wait_for_function('window.T_&&document.querySelector("#title")',timeout=60000)
f.save('a.jpg',9,.55); f.close()

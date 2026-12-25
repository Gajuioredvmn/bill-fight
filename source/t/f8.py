from flow import *
import json
sv=dict(prog=4,learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=1))
f=Flow(save=json.dumps(sv)); f.g.wait_for_timeout(300)
f.tap('#title .b'); f.g.wait_for_timeout(700); f.snap('續攤說明'); f.ev("()=>{T_.bot=2}"); f.tap('#ew .a'); f.g.wait_for_timeout(3000); f.run(1.2); f.g.wait_for_timeout(1500); f.run(1.0); f.snap('第一攤')
for r in range(3):
    for k in range(40):
        f.run(1.5)
        if f.ev("()=>!!document.querySelector('#mn')"): break
    f.g.wait_for_timeout(300); f.snap('加點%d'%r); f.tap('#mn .opt'); f.g.wait_for_timeout(3500); f.run(1.5); f.g.wait_for_timeout(1000); f.run(2); f.snap('第%d攤'%(r+2))
f.ev("()=>{T_.bot=0}")
for r in range(3):
    for k in range(90):
        f.run(2)
        if f.ev("()=>T_.G.f&&T_.G.f.over"): break
    f.run(1); f.snap('輸%d'%r); f.run(2); f.g.wait_for_timeout(3500); f.run(2.5); f.g.wait_for_timeout(300); f.run(.5)
f.g.wait_for_timeout(900); f.snap('結帳'); f.save('a.jpg',6,.7); f.close()

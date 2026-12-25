from flow import *
import json
sv=dict(prog=4,learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=1))
f=Flow(save=json.dumps(sv)); f.g.wait_for_timeout(300); f.tap('#title .c'); f.g.wait_for_timeout(700); f.snap('雙人說明'); f.tap('#dw .a'); f.g.wait_for_timeout(2500); f.run(.8); f.snap('等'); n=0
for i in range(60):
    f.run(.25)
    if i%7==2 and n<4: f.snap('發牌'); n+=1
    f.ev("()=>0")
# 亂拍
for i in range(4): f.g.mouse.click(200,650 if i%2 else 200); f.run(.12); f.snap('拍'); f.run(2.6)
f.ev("()=>(document.querySelector('#duoui .gear')||document.querySelector('#duoui .c')).click()"); f.run(1); f.g.wait_for_timeout(900); f.run(1); f.g.wait_for_timeout(900); f.snap('回標題'); print(f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()+' '+T_.G.mode")); f.save('b.jpg',7,.7)
if not f.ev("()=>!!document.querySelector('#title')"): f.close(); sys.exit()
f.fr=[]
f.tap('#title .b'); f.g.wait_for_timeout(700); f.snap('續攤說明'); f.ev("()=>{T_.bot=2}"); f.tap('#ew .a'); f.g.wait_for_timeout(3000); f.run(1.2); f.g.wait_for_timeout(1500); f.run(1.0); f.snap('第一攤')
for k in range(40):
    f.run(1.5)
    if f.ev("()=>!!document.querySelector('#mn')"): break
f.g.wait_for_timeout(300); f.snap('加點'); f.tap('#mn .opt'); f.g.wait_for_timeout(3500); f.run(1.5); f.g.wait_for_timeout(1000); f.run(2); f.snap('第二攤')
f.save('a.jpg',7,.7); f.close()

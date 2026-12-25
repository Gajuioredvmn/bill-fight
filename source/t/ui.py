from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['bo','jiu'],seen=dict(op=1),best=dict(ade='A',qi='S'),star=dict(ade=5,qi=7),hi=dict(ade=5200,qi=8000)))); f.g.wait_for_timeout(300)
f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.5); f.snap('牆')
f.ev("()=>{document.querySelector('#wall')?.remove();T_.G.menuEl=null;T_.playStage(1)}"); f.g.wait_for_timeout(1500)
for k in range(9): f.run(1); f.g.mouse.click(195,300); f.g.wait_for_timeout(120)
f.run(2); f.snap('開始')
for k in range(5):
    f.run(1); 
    if f.ev("()=>!!T_.G.f?.inp"): break
f.g.mouse.move(200,600); f.g.mouse.down(); f.g.mouse.move(150,560); f.run(.3); f.g.mouse.move(260,520); f.run(.2); f.snap('拖手'); f.g.mouse.up()
b=f.ev("()=>T_.G.f.bar"); f.ev("()=>{T_.G.f.gi=6}"); f.run(.1); u=f.ev("()=>{const r=document.querySelector('#ult').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}"); f.g.mouse.click(*u); f.run(.3); f.snap('大絕'); f.run(.6); f.g.wait_for_timeout(1000); f.run(.4); f.snap('大絕後'); print('ult',b,f.ev("()=>[T_.G.f.bar,T_.G.f.stat.ult]"))
it=f.ev("()=>[...document.querySelectorAll('.item')].map(e=>{const r=e.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})"); print(it); f.g.mouse.click(*it[0]); f.run(.4); f.snap('瞪'); f.run(1); f.g.mouse.click(*it[1]); f.run(.4); f.snap('收好'); print(f.ev("()=>JSON.stringify([T_.G.f.sk,T_.G.f.fx])"))
f.tap('#pause'); f.g.wait_for_timeout(300); f.snap('暫停'); t=f.ev("()=>T_.G.f.time"); f.run(1); print('停住',t,f.ev("()=>T_.G.f.time")); f.tap('#pz .hw'); f.g.wait_for_timeout(200); f.snap('怎麼搶'); f.tap('#hw .a'); f.tap('#pz .b'); f.g.wait_for_timeout(1500); f.run(3); f.snap('重來'); print(f.ev("()=>[T_.G.live,T_.G.f?.time,document.querySelectorAll('.scan,.card,#goal').length]"))
f.run(4); f.tap('#pause'); f.g.wait_for_timeout(200); f.tap('#pz .c'); f.g.wait_for_timeout(1500); f.run(1); f.snap('不搶了'); print(f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()"))
f.save('b.jpg',7,.6); f.close()

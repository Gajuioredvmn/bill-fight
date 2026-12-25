from flow import *
import json
sv=dict(prog=4,best=dict(ade='S',qi='A',yi='B',jiu='C'),learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=1))
f=Flow(save=json.dumps(sv)); f.g.wait_for_timeout(400); f.snap('標題'); f.tap('#title .gear'); f.g.wait_for_timeout(300); f.snap('設定'); f.tap('#st .a'); f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.6); f.snap('看板牆'); f.tap('#wall .slots .item'); f.g.wait_for_timeout(300); f.tap('#ps .chs .item'); f.snap('選招'); f.tap('#ps .a'); f.tap('#wall .x'); f.g.wait_for_timeout(900)
# 贏的發票
f.ev("()=>{T_.bot=2;document.querySelector('#title').remove();T_.sv.learned=['ade','qi','yi'];T_.playStage(3).then(r=>window.R_=r)}"); f.g.wait_for_timeout(3000)
for k in range(60):
    f.run(1.5); f.ev("()=>{const b=document.querySelector('.rep');if(b)b.click()}")
    if f.ev("()=>T_.G.f&&T_.G.f.over"): break
f.run(.5); f.snap('贏了'); f.run(2.2); f.snap('對手認輸'); f.run(4); f.g.wait_for_timeout(1600); f.snap('發票')
f.save('a.jpg',4,.9); f.close()

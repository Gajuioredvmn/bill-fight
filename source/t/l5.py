from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("i=>{document.querySelector('#title')?.remove();T_.bot=1;T_.playStage(i)}",4); f.g.wait_for_timeout(1800); n=0
for k in range(170):
    f.run(.6,1/60)
    f.ev("()=>document.querySelector('#duel .rep')?.click()")
    if f.ev("()=>!!document.querySelector('.card .tp')"): f.g.wait_for_timeout(520); f.g.mouse.click(206,500)
    lp=f.ev("()=>T_.G.f?.lp")
    if lp==3:
        n+=1
        if n in(1,4,9,16,25,36): f.snap(f'{k*.6:.0f}')
    if n>36: break
f.save('l5.jpg',6,.6); f.close()

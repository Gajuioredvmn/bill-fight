from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
for i,ts in ((4,(14,20,33)),(1,(12,20,45))):
    f.ev("i=>{document.querySelector('#title')?.remove();T_.bot=1;T_.playStage(i)}",i); f.g.wait_for_timeout(1800); t=0
    while t<ts[-1]+1:
        f.run(.5,1/60); t+=.5; f.ev("()=>document.querySelector('#duel .rep')?.click()")
        if t in ts: f.snap(f'{i} {t}')
    f.close(); f2=f.fr; f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.fr=f2; f.g.wait_for_timeout(200)
f.save('x.jpg',6,.7); f.close()

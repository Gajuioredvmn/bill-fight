from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=1,learned=['ade'],load=['ade'],seen=dict(op=1)))); f.g.wait_for_timeout(300); f.ev("()=>{document.querySelector('#title')?.remove();T_.playStage(1)}"); f.g.wait_for_timeout(1500); n=0
for k in range(60):
    f.run(.5,1/60); f.g.wait_for_timeout(10)
    if k<14: f.g.mouse.click(195,300)
    if f.ev("()=>!!document.querySelector('.card')"):
        n+=1
        if n in(1,4): f.g.wait_for_timeout(200); f.snap(str(k))
        if n==6: f.g.wait_for_timeout(500); f.g.mouse.click(195,300); f.run(.6); f.snap('點了')
    if n>7: break
f.save('c.jpg',3,1); f.close()

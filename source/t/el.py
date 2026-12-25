from flow import *
import json
f=Flow(save=json.dumps(dict(prog=9,end=1,learned=['ade'],load=['ade'],seen=dict(op=1)))); f.g.wait_for_timeout(300); f.tap('#title .b'); f.g.wait_for_timeout(700); f.tap('#ew .a'); f.g.wait_for_timeout(2500); n=0
for k in range(260):
    f.run(.4); f.g.wait_for_timeout(25)
    if k%3==0: f.ev("()=>{const p=T_.G.f;if(p&&p.play&&p.inp){p.stat.hit++}}")
    s=f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()+' '+document.querySelectorAll('.faces svg,.faces canvas,.faces div,.faces img,.faces span').length")
    if k%6==0: f.snap(str(k))
    if 'ee' in s: f.g.wait_for_timeout(600); f.snap('結帳'); break
print(s); f.save('b.jpg',8,.5); f.close()

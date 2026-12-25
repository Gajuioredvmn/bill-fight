from flow import *
import json
f=Flow(save=json.dumps(dict(prog=4,learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(300)
f.tap('#title .b'); f.g.wait_for_timeout(700); f.ev("()=>{T_.bot=2}"); f.tap('#ew .a'); f.g.wait_for_timeout(3000)
for k in range(60):
    f.run(1.5); f.g.wait_for_timeout(60)
    if k%6==0: f.snap(str(k))
    q=f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()+' '+T_.G.mode+' '+(T_.G.f?T_.G.f.time?.toFixed(1)+' '+T_.G.f.d?.id+' over'+T_.G.f.over+' '+T_.G.f.bar:'x')")
    print(k,q)
    if 'mn' in q or 'el' in q.split(' ')[0]: break
f.save('ez.jpg',6,.6); f.close()

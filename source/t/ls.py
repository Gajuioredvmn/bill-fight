from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,learned=['ade'],load=['ade'],seen=dict(op=1)))); f.g.wait_for_timeout(300); f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;T_.playStage(8)}"); f.g.wait_for_timeout(1500); st=0
for k in range(140):
    f.run(1,1/30); f.g.wait_for_timeout(15); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if st==0 and k<14: f.g.mouse.click(195,300)
    i=f.ev("()=>[T_.G.f?.lp,T_.G.f?.bar,T_.G.f?.time]")
    if st==0 and i[0]==0 and (i[2] or 0)>1.0 and len(f.fr)<2: f.ev("()=>{T_.G.f.gi=6}"); f.snap(f'招 {i}')
    if st==0 and i[0]==1: f.run(.35); f.snap('拉回去'); f.run(4); f.snap(f'{i}'); f.ev("()=>{T_.G.f.mv(-400)}"); st=1; T0=k
    s=f.ev("()=>document.querySelector('#ls')?1:0")
    if st==1 and s: f.g.wait_for_timeout(500); f.snap('輸'); f.tap('#ls .a'); f.g.wait_for_timeout(1800); st=2; n=k
    if st==2 and k>n+6: f.snap(f'重來 {i}'); 
    if st==2 and k>n+9: break
f.save('d.jpg',8,.8); f.close()

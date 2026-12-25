from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=4,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(300)
def go(): f.tap('#title .c'); f.g.wait_for_timeout(700); f.tap('#dw .a'); f.g.wait_for_timeout(2500)
def tapall(): f.ev("()=>{for(const y of[.25,.75]){for(const t of['pointerdown','pointerup'])document.querySelector('#ui').dispatchEvent(new PointerEvent(t,{pointerId:y*100,clientX:195,clientY:innerHeight*y,bubbles:true}))}}")
for gm in ['grab','rally','wheel','tins','count']:
    f.ev("g=>{T_.df=g}",gm); go(); f.run(.6); tapall(); f.run(1.7)
    f.tap('#duoui .gear')
    for _ in range(4): f.run(.5); f.g.wait_for_timeout(350)
    print(gm,f.ev("()=>[!!document.querySelector('#title'),!!T_.G.duo,!!T_.G.ds,document.querySelectorAll('#duoui').length,T_.St.S.sc.children.length]"))
f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;T_.playStage(3)}"); f.g.wait_for_timeout(2500)
k=0
for t in range(460):
    f.run(.1,1/60); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if t%60==0: f.g.mouse.click(195,300)
    b=f.ev("()=>{const m=T_.G.V&&T_.G.V.m;return m?m.h.L.q.length>1&&m.h.R.q.length>1:0}")
    if b and k<16 and t%2==0: f.snap(f'{t/10}'); k+=1
f.save('d3.jpg',8,.6); f.close()

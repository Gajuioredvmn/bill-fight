from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=4,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(300); f.ev("()=>{T_.df='grab'}"); f.tap('#title .c'); f.g.wait_for_timeout(700); f.snap('說明'); f.tap('#dw .a'); f.g.wait_for_timeout(2500)
tap="k=>{const y=innerHeight*(k==='a'?.75:.25);for(const t of['pointerdown','pointerup'])document.querySelector('#ui').dispatchEvent(new PointerEvent(t,{pointerId:7+(k==='a'),clientX:195,clientY:y,bubbles:true}))}"
f.run(.6); f.snap('規則'); f.ev(tap,'a'); f.ev(tap,'b'); n=0
for t in range(900):
    f.run(1/30,1/60)
    if f.ev("()=>T_.G.ds&&T_.G.ds.wait"): f.ev(tap,'a'); f.ev(tap,'b')
    if f.ev("()=>T_.G.ds&&T_.G.ds.up&&!T_.G.ds.real"): f.ev(tap,'b'); f.run(.5); f.snap(f"b拍錯 {f.ev('()=>T_.G.ds.P.a+`-`+T_.G.ds.P.b')}"); n+=1; f.run(.4)
    if f.ev("()=>!!document.querySelector('.dend')"): break
f.run(.5); f.snap('結束'); f.ev("()=>{document.querySelector('.dend .a').click()}")
for _ in range(4): f.run(.5); f.g.wait_for_timeout(400)
f.snap('再搶一次'); f.save('d4.jpg',7,.6); f.close()

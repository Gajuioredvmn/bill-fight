from flow import *
import pen,json,time
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("i=>{document.querySelector('#title')?.remove();T_.bot=1;T_.playStage(i)}",4); f.g.wait_for_timeout(1800); T0=time.time(); tr=tc=0
for k in range(150):
    a=time.time(); f.run(.6,1/60); tr+=time.time()-a
    f.ev("()=>document.querySelector('#duel .rep')?.click()")
    if f.ev("()=>!!document.querySelector('.card .tp')"): f.g.wait_for_timeout(520); f.g.mouse.click(206,500)
    a=time.time(); R=pen.check(f) if k%4==0 else []; tc+=time.time()-a
    if k%8==0: print(round(k*.6),f.ev("()=>{const p=T_.G.f;return [p?.lp,p?.time?.toFixed(1),p?.over,p?.bar?.toFixed(0),[...document.querySelectorAll('.scr')].map(e=>e.id).join()].join(' ')}"),round(tr,1),round(tc,1),[(r[0],r[1],r[2]) for r in R][:3],flush=True)
    if time.time()-T0>200: break
f.close()

from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:1});T_.G.hud.show();await T_.stage(d,{});window.RES=1})()}",2); f.g.wait_for_timeout(1800)
k=0;pu=0
for t in range(700):
    f.run(.1,1/60); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if f.ev("()=>!!window.RES"): break
    u=f.ev("()=>!!document.querySelector('.ultn')")
    b=f.ev("()=>!!(T_.G.play||T_.play||{}).pl")
    if (b or u) and k<12:
        if k%2==0 or u: f.snap(f'{t/10:.1f} {b}{u}')
        k+=1
f.save('ul.jpg',6,.6); f.close()

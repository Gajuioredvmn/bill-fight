from flow import *
import json,cv2,numpy as np
P=[]
for i in map(int,sys.argv[1].split(',')):
    f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
    f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();await T_.stage(d,{from:1});window.RES=1})()}",i); f.g.wait_for_timeout(1500)
    n=g=0
    for t in range(1100):
        f.run(.1,1/60); f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
        u=f.ev("()=>{const e=document.querySelector('.ultn');return window.RES?9:e?(e.classList.contains('go')?2:1):0}")
        if u==9: break
        if u==1:
            n+=1
            if n==5: f.snap(f'{i} 前')
        if u==2:
            g+=1
            if g==8: f.snap(f'{i} 名'); break
    f.save(f'ub{i}.jpg',2,.5); f.close()

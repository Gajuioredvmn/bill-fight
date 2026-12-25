# 新玩法測試：g.py 關卡 out.jpg [bot 0/1] [每幾秒拍] [最多幾張] [w h] [diff]
from flow import *
import json,os
from clipg import CJS
from collections import Counter
i=int(sys.argv[1]); out=sys.argv[2]; bot=int(sys.argv[3]) if len(sys.argv)>3 else 1; step=float(sys.argv[4]) if len(sys.argv)>4 else 3; mx=int(sys.argv[5]) if len(sys.argv)>5 else 24
w,h=(int(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 else (390,844)
sv=dict(prog=9,end=1,diff=int(sys.argv[8]) if len(sys.argv)>8 else 1,learned=[],load=[],seen=dict(op=1,tut=1))
f=Flow(w,h,save=json.dumps(sv)); f.g.wait_for_timeout(300)
f.ev("([i,b])=>{document.querySelector('#title')?.remove();T_.bot=b;T_.br=%s;T_.bv=%s;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const r=await T_.stage(d,{});window.RES=[r.r,Math.round(r.f.stat.t),r.f.bar|0,JSON.stringify(r.f.stat)]})()}"%(os.environ.get("BR",".26"),os.environ.get("BV","1.1")),[i,bot]); f.g.wait_for_timeout(2200)
t=0
ST=float(os.environ.get('START','0'))
while t<ST:
    f.run(1); t+=1; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
CL=os.environ.get('CLIP'); C_=Counter()
try:
    for k in range(mx):
        if CL:
            n=round(step/.25)
            for q in range(n):
                f.run(.25,1/60)
                for x in f.ev(CJS): key=' '.join(x.split(' ')[:2]) if '碰' not in x else x.split(' ')[0]; C_[key]+=1; (C_[key]<=2) and print(f'{t+q*.25:.1f}',x,flush=True)
        else: f.run(step)
        t+=step
        f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
        b=f.ev("()=>T_.G.f?.bar|0"); f.snap(f'{t:.0f}s {b}')
        r=f.ev("()=>window.RES||null")
        if r: print(r); break
except Exception as e: print('例外',str(e)[:900])
f.save(out,8 if w<h else 4,.6 if w<h else .5); print(dict(C_)); f.close()

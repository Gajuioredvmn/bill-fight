# 完全不會玩的人看到什麼：idle.py 攤 段 張數 間隔 出圖（卡片會點掉，其他都不按）
from flow import *
import json
i,frm,n,dt,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("([i,k])=>{document.querySelector('#title')?.remove();const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const q=T_.stage(d,{});T_.G.f.o.from=k;await q})()}",[i,frm]); f.g.wait_for_timeout(1500)
k=0; g=0
while k<n and g<400:
    g+=1
    if f.ev("()=>!!document.querySelector('.card:not(.out)')"):
        f.run(.3,1/60); f.g.wait_for_timeout(520); f.g.mouse.click(206,300); f.run(.1,1/60); continue
    if not f.ev("()=>!!(T_.G.f&&(T_.G.f.inp||!T_.G.f.play))"): f.run(.1,1/60); continue
    f.run(dt,1/60); f.snap(f'{k}'); k+=1
f.save(out,8,.62); f.close()

# 連續畫面：seq.py 段 開始秒 張數 間隔 出圖
from flow import *
import json
frm,t0,n,dt,out=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; i=int(sys.argv[6]) if len(sys.argv)>6 else 3
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("([i,k])=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();const q=T_.stage(d,{po:{from:k}});T_.G.f.o.from=k;await q})()}",[i,frm]); f.g.wait_for_timeout(1500)
f.run(t0,1/60)
for k in range(n): f.run(dt,1/60); r=f.ev("()=>window.__rl"); f.snap(f'{t0+k*dt:.2f} {r[0][0]+r[1][1] if r else ""}{r[3] if r else ""}')
f.save(out,8,.62); f.close()

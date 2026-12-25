# 不按，慢慢看手怎麼動：seq2.py 段 br 開始 張 間隔 出圖
from flow import *
import json
frm,br,t0,n,dt,out=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; i=int(sys.argv[7]) if len(sys.argv)>7 else 3; sc=float(sys.argv[8]) if len(sys.argv)>8 else .62
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("([i,k,br])=>{T_.br=br;T_.bv=.5;document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();const q=T_.stage(d,{});T_.G.f.o.from=k;await q})()}",[i,frm,br]); f.g.wait_for_timeout(1500)
f.run(t0,1/60)
for k in range(n): f.run(dt,1/60); f.snap(f'{t0+k*dt:.2f}')
f.save(out,8,sc); f.close()

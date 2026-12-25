from flow import *
import json,os
from clipg import CJS
from collections import Counter
ids=[int(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
for i in ids:
    f.ev("(i)=>{window.RES=null;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{run:async p=>{await p.sig();await p.ultc(null);p.taunt();await p.wait(1.2);await p.finish({act:A=>{A.rest('L');A.rest('R');A.face('soft')}})}});window.RES=1})()}",i); f.g.wait_for_timeout(1500)
    C=Counter(); T=0
    for k,(dt,lab) in enumerate([(.45,'招牌1'),(.2,'招牌2'),(.2,'招牌3'),(.2,'招牌4'),(1.3,'絕招1'),(.6,'絕招2'),(.35,'絕招3'),(.5,'絕招4'),(1.3,'得手'),(1.3,'講不下去'),(.5,'2')]):
        n=max(1,round(dt/.1))
        for q in range(n):
            f.run(dt/n,1/60); T+=dt/n
            for x in f.ev(CJS): C[x.split(' ')[0]+' '+x.split(' ')[-1]]+=1
        f.snap(f'{i} {lab}')
    print(i,dict(C.most_common(6)),flush=True)
    f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.5); f.g.wait_for_timeout(300)
f.save(out,11,.42); f.close()

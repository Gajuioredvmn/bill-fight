# 講話比手勢：每人 3 句，看手＋查穿模＋手腕角度
from flow import *
import json
from clipg import CJS
from collections import Counter
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
for i in [int(x) for x in sys.argv[1].split(',')]:
    f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.hide();await T_.stage(d,{run:async p=>{T_.G.hud.hide();const V=T_.G.V;V.a.noemo=1;p.pose('ready');await p.wait(99)}})})()}",i); f.g.wait_for_timeout(1300); f.run(.6)
    C=Counter()
    for n,(em) in enumerate(['hearty','scold','panic','melt>shy']):
        f.ev("([em,n])=>{const a=T_.G.V.a,s={d:1.5,em,vi:'aioua',t0:0,hold:1};a.gi=[0,2,4,1][n];delete a.update;const u=a.update.bind(a);a.update=(dt,g)=>{a.sp=s;a.amp=.35+.35*Math.abs(Math.sin((a.st0||0)*9));u(dt,g)}}",[em,n])
        for q in range(12):
            f.run(.13,1/60)
            for x in f.ev(CJS): C[x[:44]]+=1
            if q in(4,8): f.snap(f'{i} {em}'); f.fr[-1]=f.fr[-1].crop((0,200,390,740))
        f.ev("()=>{delete T_.G.V.a.update;T_.G.V.a.sp=null}"); f.run(.4,1/60)
    print(i,dict(C.most_common(5)),flush=True)
    f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.3); f.g.wait_for_timeout(200)
f.save(sys.argv[2],8,.5); f.close()

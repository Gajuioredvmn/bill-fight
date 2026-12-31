# 每個人講三句，各截 4 格臉：python3 t/spk.py 0,1,2 key1,key2,key3 out.jpg
from flow import *
import json
ids=[int(x) for x in sys.argv[1].split(',')]; keys=sys.argv[2].split(',')
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
for i in ids:
    f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.hide();await T_.stage(d,{run:async p=>{T_.G.hud.hide();const V=T_.G.V;V.a.noemo=1;p.pose('ready');T_.camx=1;await p.wait(99)}})})()}",i); f.g.wait_for_timeout(1300); f.run(.3)
    for k in keys:
        f.ev("k=>{const a=T_.G.V.a,L=T_.A.AU.meta()[T_.G.V.d.id][k][0],s={d:L[1],em:L[3],vi:L[4],t0:0,hold:1};const u=a.update.bind(a);a.update=(dt,g)=>{a.sp=s;a.amp=.35+.35*Math.abs(Math.sin((a.st0||0)*11));a.talkT=1;u(dt,g)};window.LL=L[2]+' '+L[3];const C=T_.St.C,v=T_.St.v3,h=a.head.p.y+a.root.position.y+.055;C.tp.set(0,h-.01,.66);C.tl.set(0,h-.03,-.28);C.tf=32;C.k=30;if(T_.G.f)T_.G.f.cam=null}",k)
        d=f.ev("k=>T_.A.AU.meta()[T_.G.V.d.id][k][0][1]",k)
        for q in (.12,.3,.3,.2): f.run(max(.05,d*q),1/60); f.snap(f.ev("()=>window.LL")[:16]); f.fr[-1]=f.fr[-1].crop((0,150,390,690))
        f.ev("()=>{delete T_.G.V.a.update}"); f.run(.6,1/60)
    f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.3); f.g.wait_for_timeout(200)
f.save(sys.argv[3],8,.5); f.close()

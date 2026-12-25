from flow import *
import json
ids=[int(x) for x in sys.argv[1].split(',')]; ems=sys.argv[2].split(',')
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
for i in ids:
    f.ev("(i)=>{const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.hide();await T_.stage(d,{run:async p=>{T_.G.hud.hide();const V=T_.G.V;V.a.noemo=1;p.pose('ready');T_.camx=1;await p.wait(99)}})})()}",i); f.g.wait_for_timeout(1300); f.run(.3)
    y=-.1 if i==7 else 0
    for e in ems:
        f.ev("([e,y])=>{const C=T_.St.C,v=T_.St.v3;T_.G.V.a.emote(e,3);const h=T_.G.V.a.head.p.y+T_.G.V.a.root.position.y+(+(window.OY||0));C.tp.set(0,h-.03,.42);C.tl.set(0,h,-.28);C.tf=32;C.k=30;if(T_.G.f)T_.G.f.cam=null}",[e,y]); f.run(.45,1/60); f.snap(f'{i}{e}')
        f.fr[-1]=f.fr[-1].crop((0,120,390,620))
    f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.3); f.g.wait_for_timeout(200)
f.save(sys.argv[3],len(ems),.62); f.close()

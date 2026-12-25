from flow import *
import json
sv=dict(prog=9,learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['qi','hao'],seen=dict(op=1,tut=1))
f=Flow(save=json.dumps(sv)); f.ev("()=>document.querySelector('#title').remove()")
def go(i,sp,ts,n='',rnd=0):
    f.ev("i=>{T_.bot=0;T_.playStage(i)}",i); f.g.wait_for_timeout(2600)
    for _ in range(4): f.g.mouse.click(200,300); f.g.wait_for_timeout(140); f.run(.15)
    f.run(3.2)
    if rnd: f.ev("r=>{const f=T_.G.f;f.round=r-1;f.nextRound()}",rnd); f.run(1.3)
    f.ev("s=>{const f=T_.G.f;f.As=[];f.toks=[];if(s.startsWith('p:')){T_.G.V.on_foeult();f.pattern(s.slice(2),{ult:1,pal:1})}else f.special(s)}",sp); t=0
    for x in ts: f.run(x-t); t=x; f.snap(sp+' '+str(x))
    f.ev("()=>{T_.G.live=0;T_.G.onPause=null;for(const e of document.querySelectorAll('.scr'))e.remove()}")
go(1,'notify',[1.2,2.4]); go(2,'toilet',[1.8,2.8,3.6],rnd=1); go(2,'p:L R L R B',[.7,1.4]); go(8,'shutter',[1.0,9,18],rnd=2); go(4,'calc',[.8]); go(8,'dish',[2.4,3.2])
f.save('a.jpg',7,.6); f.close()

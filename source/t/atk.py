from lab import *
i=int(sys.argv[1]); L=Lab(quiet=False); L.open(i)
for q in sys.argv[3].split(','):
    ty,sd,*r=q.split(':'); fe='f' in(r[0] if r else ''); L.ev("([t,s,f])=>{f_=window.f;f_.hold.on=false;V.m.stop();V.hs=0;FXM.clearFx();state('ready',{});step(1.2,1/30);window.A_=atk(t,s,{wind:.8,go:.6,fe:f})}",[ty,sd,fe])
    L.ev("step(.7,1/60)"); L.snap(q+' 起手'); L.ev("step(.1+.36,1/60)"); L.snap('出手 60%'); L.ev("step(.18,1/60)"); L.snap('快到'); 
    if len(r)<2: L.ev("(t)=>{const f=window.f;if(t==='H'||t==='W')f.holdOn();else f.act({L:'L',R:'R',S:'U',G:'D',E:'D',I:'L'}[t]||'L')}",ty)
    for d,n in((.055,'+.05'),(.06,'+.11'),(.10,'+.21'),(.25,'+.46')): L.ev("t=>step(t,1/60)",d); L.snap(n)
L.save(sys.argv[2],cols=7,sc=.72); L.close()

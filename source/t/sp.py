from lab import *
# sp.py 對手 out.jpg 招:t1,t2..:動作;...
i=int(sys.argv[1]); L=Lab(quiet=False); L.open(i,pals=(i==2)); n=0
for q in sys.argv[3].split(';'):
    nm,ts,*ac=q.split(':'); L.ev("n=>{const f=window.f;f.fx={};f.over=null;f.pause=null;f.bar=50;V.mono=0;V.ultN=0;f.hold.on=false;f.dishes=0;V.m.stop();V.m.mode='rest';V.hs=0;V.a.over=null;FXM.clearFx();state('ready',{});step(1.0,1/30);if(SP[n]){f.special(n)}else {V.on_foeult();f.pattern(n,{ult:1,pal:n.includes('B')&&V.pals.length?1:0})}}",nm); t=0
    for k,x in enumerate(ts.split(',')):
        x=float(x); L.ev("t=>step(t,1/60)",x-t); t=x
        if ac and k<len(ac[0].split(',')) and ac[0].split(',')[k]: L.ev(ac[0].split(',')[k].replace('~',','))
        L.snap(f'{nm} {x}'); n+=1
L.save(sys.argv[2],cols=int(sys.argv[4]) if len(sys.argv)>4 else 7,sc=.72); L.close()

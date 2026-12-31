from flow import *
import json
from clipg import CJS
from collections import Counter
f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1))),quiet=True); f.g.wait_for_timeout(200)
for i in [int(x) for x in sys.argv[1].split(',')]:
    f.ev("i=>{document.querySelector('#title')?.remove();T_.bot=1;window.RES=0;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();await T_.stage(d,{});window.RES=1})()}",i); f.g.wait_for_timeout(1500); C=Counter();n=0;sp=0
    while n<260 and not f.ev("()=>RES"):
        f.run(.3); f.ev("()=>document.querySelector('#duel .rep')?.click()"); n+=1; sp+=f.ev("()=>T_.G.V.a?.sq?1:0")
        try:
            L_=f.ev(CJS)
            for x in L_:
                C[x[:60]]+=1
                if '身體' in x: print('  ',n,x[:40],f.ev("()=>{const a=T_.G.V.a;return JSON.stringify([a.sgT>0,a.em&&a.em.n,a.se,a.sq&&a.sq.txt,a.h.R.pose,a.h.R.tP.toArray().map(x=>+x.toFixed(2)),!!a.over,T_.G.f.lp])}"))
        except Exception as e: pass
    B=Counter()
    for x,c in C.items(): B[' '.join(x.split(' ')[:2])]+=c
    mx=sorted(C,key=lambda x:-int((x.split(' ')+['0','0','0'])[2]) if (x.split(' ')+['0']*3)[2].isdigit() else 0)[:3]
    print(i,'查',n,'次，講話中',sp,dict(B.most_common(5)),mx,[e[:100] for e in f.errs if '404' not in e and 'load resource' not in e][:2],flush=True); f.ev("()=>{T_.G.f?.kill?.('win')}"); f.run(.4); f.g.wait_for_timeout(300)
f.close()

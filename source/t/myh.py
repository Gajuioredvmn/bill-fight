from lab import *
L=Lab(quiet=False); L.open(0); L.ev("state('ready')"); L.ev("step(.6,1/30)"); L.snap('正常')
for nm,p,l,f in(('上面',[0,.75,.40],[0,0,.38],50),('側面',[.75,.14,.36],[0,.06,.36],40),('近',[0,.40,.80],[-.12,.05,.40],40)):
    L.ev("([p,l,f])=>{const C=St.C;St.camCut(St.v3(...p),St.v3(...l),f);}",[p,l,f]); L.snap(nm)
print(L.ev("(()=>{const m=V.m,r=m.r;const o={};for(const s of['L','R']){const w=St.v3();const L=[];for(const b of['upperarm01.'+s,'lowerarm01.'+s,'wrist.'+s,'finger3-1.'+s,'finger3-2.'+s,'finger3-3.'+s]){r.B[b].getWorldPosition(w);L.push(w.toArray().map(v=>+v.toFixed(3)))}o[s]={L,bend:r.arm[s].bend}}return o})()"))
L.save('b.jpg',4); L.close()

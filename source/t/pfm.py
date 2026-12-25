from flow import *
import json
f=Flow(412,762,save=json.dumps(dict(prog=9,seen=dict(op=1)))); f.g.wait_for_timeout(300)
for i in (0,2,7):
    print(i,f.ev("async i=>{const t=performance.now();await T_.loadStage(T_.FOES[i],{});return Math.round(performance.now()-t)}",i),'ms 載入', f.ev("()=>{const V=T_.G.V,a=V.a,m=V.m,st={E:{st:'act',act:'laugh',t:0,dur:99},As:[],bar:50};const T=n=>{const t=performance.now();for(let k=0;k<n;k++)V.update(1/60,st);return (performance.now()-t)/n};T(60);const w=T(300);const A=a.avoid,B=m.avoid,ka=a.keepPP,kb=m.keepPP;a.avoid=m.avoid=a.keepPP=m.keepPP=()=>{};const o=T(300);a.avoid=A;m.avoid=B;a.keepPP=ka;m.keepPP=kb;return ['有避讓',w.toFixed(2),'沒有',o.toFixed(2),'毫秒一格'].join(' ')}"))
f.close()

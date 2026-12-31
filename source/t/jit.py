# 誰的手在抖：jit.py 攤 秒 [fps] [段] → 每個人、每個部位，來回跳（上一格往前、這一格往後，都超過 0.4mm）的次數和幅度
from flow import *
import json,numpy as np
i=int(sys.argv[1]); secs=float(sys.argv[2]); fps=int(sys.argv[3]) if len(sys.argv)>3 else 60; frm=int(sys.argv[4]) if len(sys.argv)>4 else 0
f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1))),quiet=True); f.g.wait_for_timeout(200)
f.ev("([i,k])=>{document.querySelector('#title')?.remove();T_.bot=1;T_.br=.35;T_.bv=.6;window.RES=0;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const q=T_.stage(d,{});T_.G.f.o.from=k;await q;window.RES=1})()}",[i,frm]); f.g.wait_for_timeout(1500)
f.ev("""()=>{window.JT={};const v={x:0};window.JREC=()=>{const V=T_.G.V;if(!V.a)return;const A=[['對手',V.a],['工讀生',V.k],['我',V.m],...(V.pals||[]).map((p,i)=>['姊妹'+i,p])];
 for(const [n,a] of A){if(!a||!a.r)continue;const vis=!a.g||a.g.visible;for(const s of['L','R']){const B=a.r.B,q=(k,b)=>{const e=b.matrixWorld.elements,o=JT[n+' '+k+s]??=[];while(o.length<JN)o.push(null);o.push(vis?[e[12],e[13],e[14]]:null)};q('手腕',B['wrist.'+s]);q('手肘',B['lowerarm01.'+s]);q('食指',B['finger2-3.'+s]);q('小指',B['finger5-3.'+s]);const p=a.h&&a.h[s].prop;const o=JT[n+' 道具'+s]??=[];while(o.length<JN)o.push(null);o.push(p&&p.visible&&vis?p.position.toArray():null)}
  const e=a.r.B.head?.matrixWorld.elements;if(e){const o=JT[n+' 頭']??=[];while(o.length<JN)o.push(null);o.push(vis?[e[12],e[13],e[14]]:null)}}JS.push([V.a.over?'over':'',T_.G.f?.lp,T_.G.f?.busy,V.a.h.L.pn,V.a.h.R.pn,V.a.h.L.pose,V.a.h.R.pose,V.a.sgT>0?'招牌':'',...['L','R'].map(s=>V.a.h[s].P.toArray().map(x=>+x.toFixed(3)).join('/')+'→'+V.a.h[s].tP.toArray().map(x=>+x.toFixed(3)).join('/'))].join(' '));JN++};window.JN=0;window.JS=[]}""")
n=int(secs*fps)
for k in range(0,n,20):
    f.ev("async d=>{window.__nr=1;for(let i=0;i<20;i++){T_.frame(d);JREC();await 0}window.__nr=0;document.querySelector('#duel .rep')?.click();await new Promise(r=>setTimeout(r,0))}",1/fps)
    if f.ev("()=>RES"): break
D=f.ev("()=>JT"); R=[]
for k,a in D.items():
    X=np.array([x if x else [np.nan]*3 for x in a],float)*1000; v=np.diff(X,axis=0); m=np.linalg.norm(v,axis=1); dot=(v[1:]*v[:-1]).sum(1); lo=np.minimum(m[1:],m[:-1]); bad=(dot<0)&(lo>.4); c=int(np.nansum(bad))
    if c: w=np.where(bad)[0]; b=lo[bad]; R.append((c*np.median(b),k,c,round(float(np.median(b)),2),round(float(b.max()),1),[round(float(x)/fps,1) for x in w[::max(1,len(w)//6)]][:7]))
R.sort(reverse=True); print(f'== {i} {fps}fps 段{frm}',[e[:120] for e in f.errs if '404' not in e][:2])
for r in R[:int(sys.argv[5]) if len(sys.argv)>5 else 0]: print(f'{r[1]:12s} 來回 {r[2]:5d} 次  一般 {r[3]}mm 最大 {r[4]}mm  秒 {r[5]}')

print('--連續抖'); JSS=f.ev('()=>JS'); SH=[]
for k,a in D.items():
    if '道具' in k and 0: continue
    X=np.array([x if x else [np.nan]*3 for x in a],float)*1000; v=np.diff(X,axis=0); m=np.linalg.norm(v,axis=1); dot=(v[1:]*v[:-1]).sum(1); lo=np.minimum(m[1:],m[:-1]); b=((dot<0)&(lo>.4)).astype(int)
    W=int(fps*.15); c=np.convolve(b,np.ones(W),'same'); w=np.where((c>=W*.33)&(b>0))[0]
    if len(w):
        g=np.split(w,np.where(np.diff(w)>W)[0]+1); print('  ',k,len(w),'格',[(float(round(q[0]/fps,2)),float(round(q[-1]/fps,2)),round(float(np.median(lo[q])),1)) for q in g][:8]); [SH.append((int(q[0]),JSS[int(q[0])])) for q in g if '對手 手' in k and np.median(lo[q])>2]
[print('   @',round(a/fps,2),b) for a,b in SH[:8]]
np.save(f'/tmp/jit{i}.npy',D,allow_pickle=True); f.close()

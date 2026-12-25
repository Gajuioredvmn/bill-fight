# d2.py 玩法 誰準(a反應 b反應) 拍幾張 [w h] → 自動兩個人玩，並截圖
from flow import *
import json
g=sys.argv[1]; ra,rb=map(float,sys.argv[2].split(',')); every=float(sys.argv[3]); mx=int(sys.argv[4]); W,H=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (390,844)
f=Flow(W,H,save=json.dumps(dict(prog=4,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(300); f.ev('g=>{if(g!=="all")T_.df=g}',g); f.tap('#title .c'); f.g.wait_for_timeout(600); f.tap('#dw .a'); f.g.wait_for_timeout(2500)
f.ev("""([g,ra,rb])=>{const D=T_.G.ds;const R={a:ra,b:rb},el=document.querySelector('#ui')||document.body;let id=10;const st={a:{},b:{}};
 const ev=(t,i,x,y)=>el.dispatchEvent(new PointerEvent(t,{pointerId:i,clientX:x,clientY:y,bubbles:true}));const Y=k=>innerHeight*(k==='a'?.75:.25);
 const tap=(k,x)=>{const i=id++;ev('pointerdown',i,x??innerWidth/2,Y(k));ev('pointerup',i,x??innerWidth/2,Y(k))};
 const swipe=(k,d)=>{const i=id++,s=k==='a'?1:-1;ev('pointerdown',i,innerWidth/2,Y(k));ev('pointermove',i,innerWidth/2+s*d*70,Y(k));ev('pointerup',i,innerWidth/2+s*d*70,Y(k))};
 const down=k=>{if(st[k].id)return;st[k].id=id++;ev('pointerdown',st[k].id,innerWidth/2,Y(k))},up=k=>{if(!st[k].id)return;ev('pointerup',st[k].id,innerWidth/2,Y(k));st[k].id=0};
 window.BOT=dt=>{if(!T_.G.ds)return;for(const k of'ab'){const s=st[k],r=R[k]*(.8+Math.random()*.5);if(D.wait){up(k);if(Math.random()<.3)tap(k);continue}
  if(D.g==='grab'){if(D.up&&D.real){s.t=(s.t||0)+dt;if(s.t>r){tap(k);s.t=0}}else s.t=0}
  else if(D.g==='rally'&&D.r){const q=D.r();if(q.to===k){if(s.a===undefined)s.a=.95+(Math.random()+Math.random()-1)*R[k]*1.1;if(q.u>=s.a){s.a=undefined;tap(k)}}else s.a=undefined}
  else if(D.g==='wheel'&&D.w){const q=D.w(),e=Math.atan2(Math.sin(q.an-(k==='a'?0:Math.PI)+q.w*.4),Math.cos(q.an-(k==='a'?0:Math.PI)+q.w*.4));s.t=(s.t||0)-dt;if(q.tl<.9&&Math.abs(e)<.7)down(k);else{up(k);if(s.t<0&&Math.abs(e)>.5){s.t=R[k]+.3;swipe(k,e>0?-1:1)}}}
  else if(D.g==='tins'){up(k);if(D.ask!==undefined){s.t=(s.t||0)+dt;if(s.t>r+.1){s.t=0;const c=Math.random()<.85?D.ask:Math.random()*3|0;const z=T_.St.proj(D.B[c].b.position.clone());tap(k,z.x)}}else s.t=0}
  else if(D.g==='count'&&D.c){const q=D.c();if(q.on){s.t=(s.t||0)+dt;if(s.t>r)down(k)}else{s.t=0;s.u=q.gr;if(q.gr>r)up(k)}}
  else up(k)}}}""",[g,ra,rb])
import os
CK=float(os.environ.get('CK','0')); hit=''; cnt={}
CH="""()=>{const D=T_.G.ds;if(!D||D.wait||!D.M)return[];const o=[],pt={};for(const k of'ab'){const B=D.M[k].r.B;for(const s of'LR'){const L=pt[k+s]=[];for(const n in B)if(n.endsWith('.'+s)&&/finger|wrist|metacarpal/.test(n)){const p=B[n].getWorldPosition(D.M.a.h.L.P.clone());L.push(p)}}}const K=Object.keys(pt);for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let m=9;for(const p of pt[K[i]])for(const q of pt[K[j]])m=Math.min(m,p.distanceTo(q));if(m<.017)o.push(D.g+' '+K[i]+K[j]+' '+(m*1000).toFixed(0))}return o}"""
t=0;n=0;log=[];last=None
while t<200 and n<mx:
    for _ in range(max(1,round(every/.0334))):
        f.run(1/30,1/60); f.ev("()=>BOT(.0333)"); t+=1/30
        if CK:
            for x in f.ev(CH): hit=x; w=x.rsplit(' ',1); cnt[w[0]]=min(cnt.get(w[0],99),int(w[1])); cnt[w[0]+' 幀']=cnt.get(w[0]+' 幀',0)+1
        q=f.ev("()=>{const D=T_.G.ds;return D?D.g+' '+D.P.a+'-'+D.P.b+' '+[...document.querySelectorAll('.half .msg')].map(e=>e.textContent).join('/'):'x'}")
        if q!=last: log.append((round(t,1),q)); last=q
    if not CK or hit: f.snap(f'{t:.1f} {hit}'[:26]); n+=1; hit=''
    if CK and t>CK: break
    if f.ev("()=>!!document.querySelector('.dend')"): break
print(log); CK and print('手碰手',cnt); f.fr and f.save(f'd_{g}{W}.jpg',8,.6); f.close()

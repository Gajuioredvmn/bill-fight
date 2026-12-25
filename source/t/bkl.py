# 真的用滑鼠拖。人的想法：把畫面上的手掌，移到畫面上光線的某一點。
from flow import *
import json
aim=float(sys.argv[1]); react=float(sys.argv[2]); out=sys.argv[3]; W,H=844,390
f=Flow(W,H,save=json.dumps(dict(prog=1,learned=['ade'],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(300)
f.ev("()=>{document.querySelector('#title')?.remove();const o=T_.St.prop;(async()=>{await T_.loadStage(T_.FOES[1],{});T_.G.hud.show();await T_.stage(T_.FOES[1],{});window.RES=1})()}"); f.g.wait_for_timeout(1500)
INFO="""()=>{const p=T_.G.f,V=T_.G.V;if(!p||!V.a)return null;let B=null;V.g.traverse(o=>{if(o.isGroup&&o.set&&o.col)B=o});if(!B||!B.visible)return {n:1};const A=B.position.clone(),P=T_.St.proj,h=V.a.h,hs=['L','R'].filter(s=>h[s].pn&&h[s].pn.startsWith('phone'));const Q=P({clone:0,...A,copy:0}.x!==undefined?A:A);const q=P(new A.constructor(0,.075,.122));const m=V.m,s=['L','R'].map(s=>{const w=m.basis(s).getWorldPosition(A.clone()),k=m.c.B['finger3-1.'+s].getWorldPosition(A.clone());return {s,x:P(w.lerp(k,.6)).x,y:P(w).y,yy:w.y}}).sort((a,b)=>b.yy-a.yy)[0];return {a:P(A),q,m:s,bt:p.batt,ok:B.children[0].scale.z<A.distanceTo(new A.constructor(0,.075,.122))-.01,seg:p.lp}}"""
f.run(1.2); down=False; x=W/2;y=H*.7; hist=[]; tot=0; ok=0; n=0; t=0; dn=0
while t<70:
    f.run(1/30,1/60); t+=1/30
    if f.ev("()=>!!document.querySelector('.card')") or f.ev("()=>!!document.querySelector('.rep')"):
        f.ev("()=>document.querySelector('.rep')?.click()")
        if down: f.g.mouse.up(); down=False
        f.g.wait_for_timeout(60); f.g.mouse.click(W/2,H*.6); continue
    i=f.ev(INFO)
    if not i or i.get('n'): continue
    if i['seg'] and i['seg']>0: break
    hist.append((t,i['a'],i['q'])); 
    while len(hist)>1 and hist[1][0]<=t-react: hist.pop(0)
    a,q=hist[0][1],hist[0][2]; tx=a['x']+(q['x']-a['x'])*aim; ty=a['y']+(q['y']-a['y'])*aim
    if not down: x,y=W/2,H*.7; f.g.mouse.move(x,y); f.g.mouse.down(); down=True
    dx,dy=tx-i['m']['x'],ty-i['m']['y']; L=(dx*dx+dy*dy)**.5; mx=900/30; k=min(1,mx/L) if L else 0
    x+=dx*k*.7; y+=dy*k*.7; f.g.mouse.move(x,y); tot+=1; ok+=i['ok']
    if tot%25==0 and n<16: f.snap(f"{t:.1f} {'擋到' if i['ok'] else '沒擋到'} 電{i['bt']:.0f}"); n+=1
print('瞄準',aim,'擋到比例',round(ok/max(1,tot),2),'光的時間',round(tot/30,1)); f.fr and f.save(out,8,.55); f.close()

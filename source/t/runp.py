# 跑步每一格：手肘彎幾度（0＝直的）、前臂進身體幾公分
from flow import *
import json,pen
f=Flow(300,560,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("()=>{document.querySelector('#title')?.remove();const d=T_.FOES[2];(async()=>{await T_.loadStage(d,{pals:true});T_.G.hud.show();await T_.stage(d,{run:async p=>{window.PP=p;await T_.MICRO.yi[0].f(p)}})})()}"); f.g.wait_for_timeout(1500); f.run(.9,1/60)
J="()=>{const a=T_.G.V.a,B=a.r.B,q=b=>{const e=B[b].matrixWorld.elements;return[e[12],e[13],e[14]]},S=(a,b)=>a.map((v,i)=>v-b[i]),A=(a,b)=>Math.acos(a.reduce((s,v,i)=>s+v*b[i],0)/Math.hypot(...a)/Math.hypot(...b))*57.3;return[(PP.time/.56%1),...['L','R'].flatMap(s=>{const u=q('upperarm01.'+s),l=q('lowerarm01.'+s),w=q('wrist.'+s),k=q('finger3-1.'+s);return[A(S(l,u),S(w,l)),A(S(w,l),S(k,w)),-(w[2]-u[2])*100]})]}"
R=[]
for k in range(24):
    f.run(.0467,1/60); r=f.ev(J); c={x[1]:float(x[0]) for x in pen.check(f) if x[2]=='他身'}; R.append((r[0],r[1],r[2],r[3],c.get('他前臂L',0),c.get('他手L',0),c.get('他上臂L',0))); R.append(((r[0]+.5)%1,r[4],r[5],r[6],c.get('他前臂R',0),c.get('他手R',0),0))
print('相位 肘彎 腕彎 手前後cm 前臂入 手入'); [print('%.2f %4.0f %4.0f %5.1f  %4.1f %4.1f'%q[:6]) for q in sorted(R)[::2]]; f.close()

# 手腕折幾度：wrist.py 攤 [秒上限] → 每個人每隻手在每種動作裡，前臂和手掌的夾角（0＝直的），超過 55 度的列出來附圖
from flow import *
import json,time
i=int(sys.argv[1]); lim=float(sys.argv[2]) if len(sys.argv)>2 else 200; out=f'/tmp/wr{i}.jpg'
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1))),quiet=True); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;window.RES=0;T_.playStage(i).then(r=>window.RES=r)}",i); f.g.wait_for_timeout(1800)
J="""()=>{const V=T_.G.V;if(!V?.a?.r)return[];const f=T_.G.f,e=f?.E||{},R=[],lab=(V.a.sgT>0?'招牌':V.a.over?'關卡':'')+' '+(e.st||'')+':'+(e.act||e.sp||'')+' 段'+(f?.lp??'-');
 const P=b=>{const m=b.matrixWorld.elements;return[m[12],m[13],m[14]]},S=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],N=a=>{const l=Math.hypot(...a);return a.map(x=>x/l)};
 for(const[n,a]of[['對手',V.a],['工',V.k],['我',V.m],...(V.pals||[]).map((p,i)=>['姊'+i,p])]){if(!a?.r||a.g&&!a.g.visible)continue;const B=a.r.B;for(const s of['L','R']){const w=P(B['wrist.'+s]),el=P(B['lowerarm01.'+s]),k=P(B['finger3-1.'+s]),u=N(S(w,el)),h=N(S(k,w)),d=Math.acos(Math.max(-1,Math.min(1,u[0]*h[0]+u[1]*h[1]+u[2]*h[2])))*57.3;R.push([n,s,a.h?.[s]?.pn||a.h?.[s]?.pose||'',n==='對手'||n==='我'?lab:'',d,w])}}return R}"""
import pen
W={}; t=0; T0=time.time()
while time.time()-T0<420 and t<lim:
    f.run(1/30,1/60); t+=1/30
    if f.ev("()=>RES"): break
    if int(t*30)%20==0: f.ev("()=>document.querySelector('#duel .rep')?.click()")
    if int(t*30)%6==0 and f.ev("()=>!!document.querySelector('.card .tp')"): f.g.wait_for_timeout(520); f.g.mouse.click(206,500)
    for n,s,p,l,d,w in f.ev(J):
        k=(n+s,p if isinstance(p,str) else '',l); e=W.setdefault(k,[0,0,None,0,0]); e[4]+=1
        if d>55: e[1]+=1
        if d>e[0]+2 or e[0]==0:
            e[0]=max(e[0],d); e[3]=t
            if d>60:
                x,y=f.ev(pen.SC,w); f.fr=[]; f.snap(); im=f.fr.pop(); r=ImageDraw.Draw(im); r.ellipse((x-22,y-22,x+22,y+22),outline='#00ff40',width=4); r.text((4,im.height-54),f'{d:.0f}度 {n}{s} {l}',fill='#fff',stroke_width=3,stroke_fill='#000') if 0 else None; e[2]=im
L=sorted([(v[1]/30,k,v) for k,v in W.items() if v[1]],key=lambda x:-x[0]); print('==',i,f'{t:.0f}秒',[e for e in f.errs if '404' not in e][:2])
for q,(b,k,v) in enumerate(L[:22]): print(f'{q:2d} {v[0]:.0f}度  超過55度 {b:.1f}秒/{v[4]/30:.1f}秒 ',*k,f'@{v[3]:.1f}')
f.fr=[v[2] for b,k,v in L[:22] if v[2] is not None]; f.fr and f.save(out,11,.5); f.close()

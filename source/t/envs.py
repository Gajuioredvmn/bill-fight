# 紅包（飛的、拿的）從頭到尾有沒有穿過任何東西：envs.py 攤 段 step 秒 出圖 [真人]
from flow import *
import pen,json,time,io
from PIL import Image,ImageDraw
i=int(sys.argv[1]); frm=int(sys.argv[2]); step=float(sys.argv[3]); secs=float(sys.argv[4]); out=sys.argv[5]; hum=len(sys.argv)>6
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
if hum: f.ev("()=>{T_.br=.5;T_.bv=.8;T_.bs=.13;T_.be=.3;T_.bh=1}")
f.ev("([i,k])=>{document.querySelector('#title')?.remove();T_.bot=1;window.RES=0;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();const r=await T_.stage(d,{po:{from:k},from:k});window.RES=1})()}",[i,frm]); f.g.wait_for_timeout(1500); W={}; t=0; T0=time.time(); hist=[]
f.ev("k=>{const p=T_.G.f;if(p&&k)p.o.from=k}",frm)
while time.time()-T0<secs:
    f.run(step,1/60); t+=step
    if f.ev("()=>window.RES"): break
    R=[r for r in pen.check(f,.003) if 'env' in r[1] or 'env' in r[2]]
    for m,a,b,p in R:
        if len(sys.argv)>6 and True: print(round(t,2),a,b,m,f.ev('()=>window.__rl'))
        a2=a.replace('飛:env0','飛').replace('飛:env1','飛'); key=(a2,b.replace('飛:env0','飛'))
        n=hist.count(key); hist.append(key)
        if key not in W or m>W[key][0]:
            f.ev('()=>{T_.frame(1/600)}'); f.g.wait_for_timeout(40); x,y=f.ev(pen.SC,[float(v) for v in p]); W[key]=(m,round(t,2),x,y,f.g.screenshot(type='jpeg',quality=85))
K=sorted(W,key=lambda k:-W[k][0]); print('==',i,frm,round(t),'秒',f.errs[:2])
for k in K: print(k,W[k][0],'mm','次',hist.count(k),'t',W[k][1])
if K:
    K=K[:16]; o=Image.new('RGB',(300*min(8,len(K)),320*((len(K)+7)//8)))
    for j,k in enumerate(K):
        m,tt,x,y,im=W[k]; im=Image.open(io.BytesIO(im)).convert('RGB'); c=im.crop((x-100,y-100,x+100,y+100)).resize((300,300)); ImageDraw.Draw(c).text((4,4),f'{j} {m} {tt}',fill=(255,255,0)); o.paste(c,((j%8)*300,(j//8)*320))
    o.save(out)
f.close()

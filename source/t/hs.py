# 手上拿的東西 對 拿它的那隻手：hs.py 攤 step 輸出 → 每種（誰、東西、手勢）最深的一次
from flow import *
import pen,json,time
i=int(sys.argv[1]); step=float(sys.argv[2]); out=sys.argv[3]
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("([i])=>{document.querySelector('#title')?.remove();T_.bot=1;window.RES=0;T_.playStage(i).then(r=>window.RES=r)}",[i]); f.g.wait_for_timeout(1800); W={}; t=0; T0=time.time()
Q="()=>{const V=T_.G.V;if(!V||!V.a)return null;const o=[];for(const [A,k] of[[V.a,'他'],[V.m,'我']])if(A&&A.root.visible)for(const s of'LR'){const h=A.h[s];if(h.prop&&h.prop.visible)o.push([k,s,h.pn,h.pose||'?'])}return o}"
while time.time()-T0<float(sys.argv[4]):
    f.run(step,1/60); t+=step; w=f.ev("()=>{const q=s=>document.querySelector(s);if(q('#duel')){q('#duel .rep')?.click();return 'd'}return q('.rcpt')||q('#ls')?'e':'f'}")
    if w=='e': break
    H=f.ev(Q)
    if not H: continue
    D=f.ev(pen.DUMP)
    if not D: continue
    S=pen.parts(D)
    for k,s,pn,ps in H:
        a=f'{k}手上{s}:{pn}'; b=k+'手'+s
        if a not in S or b not in S: continue
        d1=pen.inside(S[a][0],*S[b]); d2=pen.inside(S[b][0],*S[a]); m=round(max(d1.max(),d2.max())*1000,1); n=int((d2>.003).sum()); key=(k,pn,ps)
        if key not in W or m>W[key][0]:
            f.ev('()=>{T_.frame(1/60)}'); f.g.wait_for_timeout(50); c=S[a][0].mean(0).tolist(); x,y=f.ev(pen.SC,c); im=f.g.screenshot(type='jpeg',quality=80); W[key]=(m,n,round(t,1),x,y,im)
import io; from PIL import Image,ImageDraw
K=sorted(W,key=lambda k:-W[k][0]); print('==',i,round(t),'秒')
for k in K: print(k,'深',W[k][0],'mm 點',W[k][1],'t',W[k][2])
o=Image.new('RGB',(260*8,280*((len(K)+7)//8)))
for j,k in enumerate(K):
    m,n,tt,x,y,im=W[k]; im=Image.open(io.BytesIO(im)).convert('RGB'); s=im.width/412; b=[int((x-75)*s),int((y-75)*s),int((x+75)*s),int((y+75)*s)]; c=im.crop(b).resize((260,260),3); d=ImageDraw.Draw(c); d.text((4,4),f'{k[1]} {k[2]} {m}',fill=(255,255,0)); o.paste(c,((j%8)*260,(j//8)*280))
o.save(out+f'{i}.png')

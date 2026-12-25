# 整攤從開場掃到贏：每 step 秒量一次，同一種穿模只留最深的那張圖
from flow import *
import pen,json,time
i=int(sys.argv[1]); step=float(sys.argv[2]); out=sys.argv[3]; mode=sys.argv[4] if len(sys.argv)>4 else 'win'
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
f.ev("([i,m])=>{document.querySelector('#title')?.remove();T_.bot=m==='win'?1:0;window.RES=0;T_.playStage(i).then(r=>window.RES=r)}",[i,mode]); f.g.wait_for_timeout(1800); W={}; t=0; T0=time.time()
WH="()=>{const q=s=>document.querySelector(s);return q('.pst')?'海報':q('#cine')?'開場 '+(q('#cine .ln')?.textContent||''):q('#duel')?'對話':q('.rcpt')?'結算':q('#ls')?'輸了':(T_.G.f?('段'+(T_.G.f.lp??'-')+' '+(T_.G.f.over||'')+' '+(document.querySelector('.ultn')?'絕招':'')):'開始')}"
while time.time()-T0<560:
    f.run(step,1/60); t+=step; print(round(t,1),round(time.time()-T0,1),flush=True); w=f.ev(WH)
    if w in('結算','輸了'): break
    if w=='對話' and int(t/step)%12==0: f.ev("()=>document.querySelector('#duel .rep')?.click()")
    if w=='海報': continue
    if f.ev("()=>!!document.querySelector('.card .tp')"): f.g.wait_for_timeout(520); f.g.mouse.click(206,500)
    for r in pen.check(f):
        k=(w.split(' ')[0],r[1],r[2])
        if k not in W or r[0]>W[k][0]+1.5:
            sc=f.ev(pen.SC,[float(v) for v in r[3]]); f.fr=[]; f.snap(); im=f.fr.pop(); x,y=sc; x0=max(0,min(im.width-206,x-103)); y0=max(0,min(im.height-206,y-103)); im=im.crop((x0,y0,x0+206,y0+206)).resize((412,412),Image.LANCZOS); x=(x-x0)*2; y=(y-y0)*2; d=ImageDraw.Draw(im); d.ellipse((x-26,y-26,x+26,y+26),outline='#00ff40',width=2); d.text((4,im.height-54),f'{r[0]}mm {r[1]}×{r[2]}'[:22],font=F,fill='#fff',stroke_width=4,stroke_fill='#000'); d.text((4,im.height-28),f'{t:.1f} {w}'[:22],font=F,fill='#ff0',stroke_width=4,stroke_fill='#000'); W[k]=(r[0],im,t,w)
L=sorted(W.items(),key=lambda x:-x[1][0]); print('==',i,'到',round(t),w,'錯誤',[e for e in f.errs if '404' not in e][:2]); [print(v[0],*k,round(v[2],1)) for k,v in L]
f.fr=[v[1] for k,v in L][:24]; f.fr and f.save(f'{out}z{i}.jpg',5,.72); f.close()

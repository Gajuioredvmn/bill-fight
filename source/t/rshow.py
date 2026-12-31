# 三回合規則的畫面：規則卡、回合字、過程、判定、推到底、加賽、輸贏畫面
from flow import *
import json
i=int(sys.argv[1]); mode=sys.argv[2]
f=Flow(390,844,save=json.dumps(dict(prog=9,learned=['ade'],load=[],seen=dict(op=1,tut=1))),quiet=True)
f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;T_.br=.3;T_.bv=1;T_.be=.1;T_.bs=.06;T_.bh=1}")
f.ev("i=>{window.R_=null;T_.playStage(i).then(r=>R_=r)}",i); f.g.wait_for_timeout(2500)
last='';k=0;hit=set()
while k<700 and len(f.fr)<24:
    f.run(.2); k+=1; f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if mode=='kom': f.ev("""()=>{const p=T_.G.f;if(p?.sub)0;const q=p?.play?p:null;if(!q)return;if(q.inR&&q._r!==q.rd){q._r=q.rd;q._t=q.time+3+Math.random()*9}if(q.inR&&q.time>q._t&&(q._k??-1)<q.rd){q._k=q.rd;q.bar=99.9;q.mv(9)}}""")
    if mode=='sub': f.ev("()=>{const f=T_.G.f;if(f&&!f.play&&f.time>1.6&&f.As.length&&!f._k){f._k=1;f.bar=100}}")
    if mode=='low': f.ev("()=>{const f=T_.G.f;if(f&&(!f.play||f.inR)&&f.time>1.6&&(f.play||f.As.length)&&!f._k){f._k=1;f.bar=.5;f.mv(-9);f.edge?.();f.check?.()}}")
    if mode=='ko': f.ev("()=>{const p=T_.G.f;if(p?.inR&&p.stp[0]===0&&p.rd<3&&p.inp&&(p._k??-1)<p.rd){p._k=p.rd;p.bar=99.9;p.mv(9)}}")
    if mode=='ot': f.ev("()=>{const p=T_.G.f;if(p?.inR&&!p.ot)p.bar=Math.min(p.bar,30)}")
    if mode=='otl': f.ev("()=>{const p=T_.G.f;if(p?.inR&&!p.ot)p.bar=Math.min(p.bar,30);if(p?.ot)p.stat.hit+=(p.inp?1:0)}")
    s=f.ev("()=>{const w=T_.G.f;return (document.querySelector('.card .vb')?.textContent||'')+'|'+(document.querySelector('#rst')?.textContent||'')+'|'+['.rcpt','#ls'].filter(x=>document.querySelector(x)).join()}")
    if s!=last: last=s; f.run(.35); f.snap(s[:26])
    if '.rcpt' in s or '#ls' in s: f.run(1.5); f.snap('end'); break
print(f.ev("()=>JSON.stringify([T_.G.f?.log,T_.G.f?.rr,T_.G.f?.why,T_.G.f?.over])"))
f.save(f'/tmp/r_{i}_{mode}.jpg',cols=8,sc=.62); f.close()

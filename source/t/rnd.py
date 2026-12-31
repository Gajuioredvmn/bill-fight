# 慢一點、會犯錯的真人：反應 br、時間誤差 bs、看錯機率 be
from flow import *
import json,time
i=int(sys.argv[1]); br,bs,be=map(float,sys.argv[2:5]); N=int(sys.argv[5]); hlp=int(sys.argv[6]) if len(sys.argv)>6 else 0; diff=int(sys.argv[7]) if len(sys.argv)>7 else 1
W=0
for n in range(N):
    t0=time.time(); f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=diff,learned=[],load=[],seen=dict(op=1,tut=1,cd=dict(rule3=1)))),quiet=True); f.g.wait_for_timeout(200)
    f.ev(f"()=>{{T_.br={br};T_.bv={1 if br<.3 else .8};T_.bs={bs};T_.be={be};T_.bh=1}}")
    f.ev("([i,h])=>{document.querySelector('#title')?.remove();T_.bot=1;window.MN=99;window.LP={};const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const r=await T_.stage(d,{help:h});window.RES=[r.r,Math.round(r.f.stat.t),r.f.bar|0,JSON.stringify(r.f.log),JSON.stringify(r.f.rr),r.f.why,'最低'+(window.MN|0),'段'+r.f.lp,'中'+r.f.stat.hit+' 好'+r.f.stat.good+' 剛好'+r.f.stat.pf+' 揮空'+r.f.stat.whiff,JSON.stringify(window.LP)]})()}",[i,hlp]); f.g.wait_for_timeout(1200); r=None
    for k in range(120):
        f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click();const p=T_.G.f,b=p?.bar;if(b!=null){MN=Math.min(MN,b);if(p.stat&&p.lp!==undefined){LP[p.lp]=p.stat.hit}}}"); r=f.ev("()=>window.RES||null")
        if r: break
    W+=bool(r and r[0]=='win'); print(i,r,[e[:200] for e in f.errs if '404' not in e][:2],f'{time.time()-t0:.0f}s',flush=True); f.close()
print('勝',W,'/',N)

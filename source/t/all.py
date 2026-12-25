from flow import *
import json,os,time
ids=[int(x) for x in sys.argv[1].split(',')]; br=float(sys.argv[2]); bv=float(sys.argv[3]); diff=int(sys.argv[4]) if len(sys.argv)>4 else 1
w,h=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (234,506)
for i in ids:
    t0=time.time(); sv=dict(prog=9,end=1,diff=diff,learned=[],load=[],seen=dict(op=1,tut=1)); f=Flow(w,h,save=json.dumps(sv)); f.g.wait_for_timeout(200); f.ev(f"()=>{{T_.br={br};T_.bv={bv}}}")
    f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;window.MN=99;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const r=await T_.stage(d,{});window.RES=[d.id,r.r,Math.round(r.f.stat.t),r.f.bar|0,'最低'+(window.MN|0),JSON.stringify(r.f.stat)]})()}",i); f.g.wait_for_timeout(1500); r=None
    try:
        for k in range(90):
            f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click();const b=T_.G.f?.bar;if(b!=null)MN=Math.min(MN,b)}"); r=f.ev("()=>window.RES||null")
            if r: break
    except Exception as e: print('例外',str(e)[:600])
    print(r,f.err if hasattr(f,'err') else '',f'{time.time()-t0:.0f}s',flush=True); f.close()

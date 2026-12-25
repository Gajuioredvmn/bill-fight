from flow import *
import json,sys,time
from collections import defaultdict
# hm.py 關卡 玩家 次數 [難度] [help]
P=dict(pro=(.24,1.2,.03,.03),mid=(.34,.9,.10,.055),nov=(.46,.6,.22,.095))
ids=[int(x) for x in sys.argv[1].split(',')]; who=sys.argv[2].split(','); N=int(sys.argv[3]); diff=int(sys.argv[4]) if len(sys.argv)>4 else 1; hp=int(sys.argv[5]) if len(sys.argv)>5 else 0
for w in who:
    r,v,e,s=P[w]
    for i in ids:
        f=Flow(234,506,save=json.dumps(dict(prog=9,end=1,diff=diff,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200)
        f.ev(f"()=>{{T_.br={r};T_.bv={v};T_.be={e};T_.bs={s};T_.bh=1;T_.bot=1;document.querySelector('#title')?.remove()}}"); R=[]
        for n in range(N):
            f.ev("([i,hp])=>{window.RES=null;window.MN=99;window.SUM=[0,0];window.SH=99;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{pals:d.id==='yi'});T_.G.hud.show();const r=await T_.stage(d,{help:hp});window.RES=[r.r,Math.round(r.f.stat.t),window.MN|0,r.f.stat.hit+r.f.stat.fool,r.f.stat.ctr?1:0,r.f.lp,r.f.pts|0,SUM[0]/Math.max(1,SUM[1]),SH]})()}",[i,hp]); f.g.wait_for_timeout(1300 if n==0 else 350); x=None
            for k in range(110):
                f.run(2,1/30); f.ev("()=>{document.querySelector('#duel .rep')?.click();const b=T_.G.f?.bar;if(b!=null){MN=Math.min(MN,b);SUM[1]++;if(b>90)SUM[0]++;const sh=T_.G.f.fx?.shut;if(T_.G.f.shutMax&&sh>0)SH=Math.min(SH,sh)}}"); x=f.ev("()=>window.RES||null")
                if x: break
            if not x: print('卡住狀態',f.ev("()=>{const p=T_.G.f,o={};for(const k in p){const v=p[k];if(v===null||typeof v!=='object')o[k]=typeof v==='function'?'fn':v}return JSON.stringify([T_.G.live,T_.G.paused,p.T?.size,p.inp&&Object.keys(p.inp),o,document.querySelector('#goal')?.innerText,[...document.querySelectorAll('.scr,.card')].map(e=>e.id||e.innerText),p.sub&&{E:p.sub.E,As:p.sub.As.length,over:p.sub.over,script:p.sub.o.script,toks:p.sub.toks,S:p.sub.S}])}"),flush=True)
            R.append(x or ['卡住',0,0,0,0,0,0,0,0])
        W=[x for x in R if x[0]=='win']; L=[x for x in R if x[0]=='lose']; av=lambda k,q=R: sum(x[k] for x in q)/max(1,len(q))
        print(w,'阿德 小琪 阿姨 舅舅 林 豪哥 伯父 阿嬤 老闆娘'.split()[i],f"贏{len(W)}/{N}",f"{av(1):.0f}秒 最低{av(2,W):.0f} 失手{av(3):.1f} 破{av(4):.1f} 頂住{av(7)*100:.0f}% 分{av(6,W):.0f}"+(f' 鐵門剩{av(8):.0f}' if i==8 else ''),'輸在',[x[5] for x in L],'卡住' if any(x[0]=='卡住' for x in R) else '',(f.err or '') if hasattr(f,'err') else '',flush=True); f.close()

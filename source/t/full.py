from flow import *
import json,time
# 從標題一路玩到結局：full.py 起始關 out.jpg [bot反應] [bot速度]
i0=int(sys.argv[1]); out=sys.argv[2]; br=sys.argv[3] if len(sys.argv)>3 else '.26'; bv=sys.argv[4] if len(sys.argv)>4 else '1.1'; stop=int(sys.argv[5]) if len(sys.argv)>5 else 99
f=Flow(390,844,save=json.dumps(dict(prog=i0,seen=dict(op=1),learned=['ade','qi'][:i0],load=['ade','qi'][:i0]))); f.g.wait_for_timeout(400); f.ev(f"()=>{{T_.bot=1;T_.br={br};T_.bv={bv};T_.be=.16;T_.bs=.075;T_.bh=1}}")
f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.5); f.snap('牆'); f.tap('#wall .go'); f.g.wait_for_timeout(2000); T=0; last=''; seen=0; t0=time.time()
while time.time()-t0<460:
    f.run(1.5,1/30); f.g.wait_for_timeout(15); T+=1.5
    s=f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()")
    f.ev("()=>{document.querySelector('#duel .rep')?.click()}")
    if s!=last: print(round(T),s,f.ev("()=>T_.G.f?.d?.id"),flush=True); last=s
    if 'res' in s: f.g.wait_for_timeout(1200); f.snap('結帳'); seen+=1; f.tap('#res .foot .a'); f.g.wait_for_timeout(900)
    elif 'ls' in s.split(','): f.snap('輸'); seen+=1; f.tap('#ls .a'); f.g.wait_for_timeout(900)
    elif 'ed' in s.split(','):
        if int(T)%9<2: f.snap('結局')
    if seen>=stop or (seen and 'wall' in s): f.run(1); f.snap('牆'); break
f.save(out,8,.6); f.close()

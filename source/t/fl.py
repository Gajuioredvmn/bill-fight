from flow import *
import pen,json
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("()=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[3];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{})})()}"); f.g.wait_for_timeout(1500)
n=0
for k in range(3000):
    f.run(1/60,1/60); r=f.ev("()=>window.__rl")
    if r and r[0]=='fly' and r[1]=='palm' and .04<r[3]<.07:
        n+=1
        if n<3: continue
        D=f.ev(pen.DUMP); S=pen.parts(D); E=f.ev("()=>{const e=T_.G.f.own.find(q=>q.name==='env'&&!q.ghost);e.updateMatrixWorld(true);return e.matrixWorld.clone().invert().elements}"); M=np.array(E).reshape(4,4).T if 'np' in globals() else None
        import numpy as np; M=np.array(E).reshape(4,4).T
        P=S['他手'+r[2]][0]; Q=(M@np.c_[P,np.ones(len(P))].T).T[:,:3]; EE=S['飛:env0'][0]; L=(M@np.c_[EE,np.ones(len(EE))].T).T[:,:3]
        print(r,'env 範圍',L.min(0).round(4),L.max(0).round(4)); m=(np.abs(Q[:,0])<L[:,0].max())&(np.abs(Q[:,1])<L[:,1].max())
        for lo in np.arange(-.08,.08,.02):
            q=Q[m&(Q[:,1]>=lo)&(Q[:,1]<lo+.02)]
            if len(q): print(f'y {lo:.2f} 手的 z 最高 {q[:,2].max():.4f} 最低 {q[:,2].min():.4f}')
        print('手範圍',Q.min(0).round(3),Q.max(0).round(3)); f.snap(); f.save('/tmp/fl.jpg',1,1); break
f.close()

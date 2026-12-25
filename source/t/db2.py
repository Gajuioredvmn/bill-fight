from flow import *
import pen,json,numpy as np,base64
f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,seen=dict(op=1,cd={})))); f.g.wait_for_timeout(200)
f.ev("(i)=>{document.querySelector('#title')?.remove();T_.bot=1;const d=T_.FOES[i];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{});window.RES=1})()}",1); f.g.wait_for_timeout(1500)
for t in range(60):
    f.run(.25,1/60); D=f.ev(pen.DUMP); o=D['ch']['他']; P=pen.f32(o['P'])
    if 'D' in o: dom=np.frombuffer(base64.b64decode(o['D']),'u1'); bn=np.array(o['bones']); I=pen.u32(o['I']); pen.CH[o['id']]=dict(I=I,lab=np.array([pen.part(b) for b in o['bones']])[dom])
    h=np.array([('finger' in b) for b in bn])[dom]; m=h&(P[:,1]<-.006)&(P[:,1]>-.1)
    if m.any():
        j=np.where(m)[0][P[m,1].argmin()]; b=bn[dom[j]]; s=b[-1]
        print(round(t*.25,2),b,P[j].round(4),f.ev("s=>{const a=T_.G.V.a,h=a.h[s];return JSON.stringify({P:h.P.toArray().map(x=>+x.toFixed(3)),pose:h.pose,lW:a.r.arm[s].lW.toArray().map(x=>+x.toFixed(3)),root:a.root.position.toArray().map(x=>+x.toFixed(3)),pts:a.r.pts(s).map(p=>+((p.y+a.root.position.y)*1000).toFixed(0)).join(' ')})}",s)); 
        if t>40: break
f.close()

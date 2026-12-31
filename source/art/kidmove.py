# 工讀生站著等的動作：從「Gangly Teen Wait / Normal Wait」挑腳站定的段落，接成一圈 → src/kidmove.json
import numpy as np, json, sys
from scipy.ndimage import gaussian_filter1d, uniform_filter1d
from scipy.spatial.transform import Rotation as Ro
sys.path.insert(0,'/home/claude/w/art'); from mocap import bvh,fk
D='/home/claude/ext/cmu/data/137/'; FPS=20
def curves(f):
    J,M,dt=bvh(D+f+'.bvh'); fr=round(1/dt); G,P=fk(J,M); sc=.0564*1.0 if 0 else 1.55/np.ptp([np.median(P['Head'][:,1]),np.median(P['LeftToeBase'][:,1])])
    ft=(np.linalg.norm(np.gradient(P['LeftFoot'],axis=0),axis=1)+np.linalg.norm(np.gradient(P['RightFoot'],axis=0),axis=1))*sc*fr; ft=uniform_filter1d(ft,fr//2)
    return dict(G=G,P={k:v*sc for k,v in P.items()},ft=ft,fr=fr)
def spans(c,th,mn):
    o=[];b=c['ft']<th;i=0
    while i<len(b):
        if b[i]:
            j=i
            while j<len(b) and b[j]: j+=1
            if (j-i)/c['fr']>=mn: o.append((i,j))
            i=j
        else: i+=1
    return o
def seg(c,a,b):
    G,P=c['G'],c['P']; s=slice(a,b); fw=G['Hips'][s].apply([0,0,1]); y=np.arctan2(*fw.mean(0)[[0,2]]); Y=Ro.from_euler('y',-y)
    ch=Y*G['Spine1'][s]; hd=ch.inv()*G['Head'][s]; hp=Y.apply(P['Hips'][s]); q=np.c_[ch.as_euler('YXZ')[:,[1,0,2]],hd.as_euler('YXZ')[:,[1,0,2]],hp]
    for sd in('Right','Left'): q=np.c_[q,ch.inv().apply(Y.apply(P[sd+'Hand'][s]-P[sd+'Arm'][s]))]
    q=gaussian_filter1d(q,c['fr']*.06,axis=0); n=int((b-a)/c['fr']*FPS); t=np.linspace(0,b-a-1,n); return np.stack([np.interp(t,np.arange(b-a),q[:,k]) for k in range(q.shape[1])],1)
if __name__=='__main__':
    for f in('137_19','137_28','137_32'):
        c=curves(f)
        for a,b in spans(c,.42,1.6):
            q=seg(c,a,b); print(f,round(a/c['fr'],1),round(b/c['fr'],1),'胸口 俯/轉/歪 幅度°',np.degrees(np.ptp(q[:,:3],axis=0)).round(0),'頭',np.degrees(np.ptp(q[:,3:6],axis=0)).round(0),'骨盆cm',(np.ptp(q[:,6:9],axis=0)*100).round(0),'右手cm',(np.ptp(q[:,9:12],axis=0)*100).round(0))
    # 接成一圈：站著、換重心、看車來了沒
    K='/home/claude/ext/cmu/data/'; D=K; Q=[]
    for f,a,b in(('082/82_08',.4,8.2),('139/139_02',.5,7.6),('040/40_10',.5,5.7),('113/113_21',1.2,8.2)):
        c=curves(f); q=seg(c,int(a*c['fr']),int(b*c['fr'])); q=np.c_[q[:,:6],q[:,9:12]]; q[:,3:6]=np.unwrap(q[:,3:6],axis=0); q-=np.median(q,axis=0); Q.append(q)
    n=int(.9*FPS); w=np.linspace(0,1,n); w=(w*w*(3-2*w))[:,None]; out=Q[0]
    for q in Q[1:]: out=np.r_[out[:-n],out[-n:]*(1-w)+q[:n]*w,q[n:]]
    out=np.r_[out[-n:]*(1-w)+out[:n]*w,out[n:-n]]
    lim=np.array([.10,.20,.09,.20,.62,.16,.03,.03,.03]); out=lim*np.tanh(out/lim)  # 太大的收斂，不硬切
    mx=np.abs(np.diff(out[:,:6],axis=0)).max(0)*FPS; print('秒',len(out)/FPS,'最快 rad/s',mx.round(2))
    json.dump(dict(f=FPS,q=[[int(round(v*1000)) for v in r] for r in out]),open('/home/claude/w/src/kidmove.json','w'),separators=(',',':'))

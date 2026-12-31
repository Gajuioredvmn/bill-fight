# 跑步：CMU 真人資料取一個步態週期（左右腳各一步）→ 胸口怎麼扭、手在胸前胸後的位置
import sys,numpy as np; sys.path.insert(0,'/home/claude/w/art')
from mocap import bvh,fk
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation as Ro
def cyc(path,N=16):
    J,M,dt=bvh(path); fr=round(1/dt); G,P=fk(J,M); sc=1.55/np.ptp([np.median(P['Head'][:,1]),np.min(P['LeftToeBase'][:,1])]); P={k:v*sc for k,v in P.items()}
    v=np.gradient(gaussian_filter1d(P['Hips'],fr*.1,axis=0),axis=0)*fr; sp=np.linalg.norm(v[:,[0,2]],axis=1); y=np.arctan2(np.median(v[:,0]),np.median(v[:,2])); Y=Ro.from_euler('y',-y); X={k:Y.apply(p) for k,p in P.items()}
    ch=Y*G['Spine1']; e=ch.as_euler('YXZ'); d=X['LeftFoot'][:,2]-X['RightFoot'][:,2]; d=gaussian_filter1d(d,fr*.02); z=[i for i in range(1,len(d)) if d[i-1]<0<=d[i] and sp[i]>1.8]
    print(path,'幀率',fr,'長',len(d)/fr,'速度',sp.mean().round(2),'週期',np.diff(z)/fr)
    o=[]
    for a,b in zip(z[:-1],z[1:]):
        if not .4<(b-a)/fr<.95: continue
        t=np.linspace(a,b,N,endpoint=False); f=lambda q:np.interp(t,np.arange(len(q)),q); hs=X['Hips'][:,1]-X['Hips'][a:b,1].mean()
        c=[f(np.unwrap(e[:,0])),f(e[:,1]),f(e[:,2]),f(hs)]
        for s in('Left','Right'):
            sh=X[s+'Arm']; al=np.linalg.norm(X[s+'ForeArm']-sh,axis=1).mean()+np.linalg.norm(X[s+'Hand']-X[s+'ForeArm'],axis=1).mean()
            for j in('Hand','ForeArm'):
                q=(X[s+j]-sh)/al  # 相對肩膀、手臂長＝1；x 左、y 上、z 前
                c+=[f(q[:,k]) for k in range(3)]
        for s in('Left','Right'):
            for A_,B_ in((s+'UpLeg',s+'Leg'),(s+'Leg',s+'Foot')):
                q=X[B_]-X[A_]; c.append(f(-np.arctan2(q[:,2],-q[:,1])))
        o.append(np.array(c))
    return np.mean(o,0) if o else None
if __name__=='__main__':
    np.set_printoptions(linewidth=200,precision=2,suppress=True)
    for f in sys.argv[1:]:
        c=cyc(f)
        if c is None: continue
        for n,r in zip(['胸扭','胸俯','胸歪','上下','左手x','左手y','左手z','左肘x','左肘y','左肘z','右手x','右手y','右手z','右肘x','右肘y','右肘z'],c): print(n,r)
def table(f,N=16):
    c=cyc(f,N); h=N//2; mir=np.array([-1,1,1]); L=c[4:10].reshape(2,3,N); R=c[10:16].reshape(2,3,N)*mir[None,:,None]
    A=(L+np.roll(R,h,axis=2))/2; yaw=c[0]-c[0].mean(); yaw=(yaw-np.roll(yaw,h))/2; b=c[3]; b=(b+np.roll(b,h))/2; roll=c[2]-c[2].mean(); roll=(roll-np.roll(roll,h))/2
    A=gaussian_filter1d(A,.7,axis=2,mode='wrap'); yaw,b,roll=[gaussian_filter1d(q,.7,mode='wrap') for q in(yaw,b,roll)]
    lg=gaussian_filter1d((c[16:18]+np.roll(c[18:20],h,axis=1))/2,.5,axis=1,mode='wrap')  # 左腿：大腿、小腿往後擺的角度
    return np.c_[A.reshape(6,N).T,yaw,roll,b-b.min(),lg.T]

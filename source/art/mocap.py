# CMU 動作捕捉（BVH）→ 站著時身體怎麼晃：胸口、頭的角度和骨盆的移動
import numpy as np, sys
from scipy.spatial.transform import Rotation as Ro
def bvh(p):
    L=open(p).read().split('MOTION'); J=[]; st=[]; cur=None
    for ln in L[0].splitlines():
        w=ln.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): J.append(dict(n=w[1],p=st[-1] if st else -1,o=None,c=[])); cur=len(J)-1
        elif w[0]=='End': cur=-9
        elif w[0]=='{': st.append(cur)
        elif w[0]=='}': st.pop(); cur=st[-1] if st else None
        elif w[0]=='OFFSET' and cur>=0: J[cur]['o']=np.array(list(map(float,w[1:4])))
        elif w[0]=='CHANNELS': J[cur]['c']=w[2:]
    m=L[1].strip().splitlines(); M=np.array([list(map(float,x.split())) for x in m[2:] if x.strip()]); return J,M,float(m[1].split()[-1])
def fk(J,M):
    G={}; P={}; k=0
    for i,j in enumerate(J):
        c=M[:,k:k+len(j['c'])]; k+=len(j['c']); ro=[x for x in range(len(j['c'])) if 'rot' in j['c'][x]]; R=Ro.from_euler(''.join(j['c'][x][0] for x in ro),c[:,ro],degrees=True)
        if j['p']<0: G[j['n']]=R; P[j['n']]=c[:,:3]
        else: q=J[j['p']]['n']; G[j['n']]=G[q]*R; P[j['n']]=P[q]+G[q].apply(j['o'])
    return G,P
if __name__=='__main__':
    for f in sys.argv[1:]:
        J,M,dt=bvh(f); G,P=fk(J,M); fr=1/dt; h=P['Hips']; sc=1.72/ (np.median(P['Head'][:,1])-min(np.median(P['LeftFoot'][:,1]),np.median(P['RightFoot'][:,1])))*.92
        ft=np.linalg.norm(np.diff(P['LeftFoot'],axis=0),axis=1)*sc*fr+np.linalg.norm(np.diff(P['RightFoot'],axis=0),axis=1)*sc*fr
        print(f.split('/')[-1],len(M),round(len(M)/fr,1),'秒','腳速/秒',[round(float(x.mean()),2) for x in np.array_split(ft,20)],'骨盆範圍 cm',((h.max(0)-h.min(0))*sc*100).round(0))

# 把所有衣服／頭髮穿上身拍一輪，挑選用
import mh,numpy as np,json,os,sys,cv2
OUT='/home/claude/w/art/out/th/'; os.makedirs(OUT,exist_ok=True)
def body(g,age,mus,wt,D={}):
    m,a=mh.base(); V=a['positions'].reshape(-1,3).astype('f8').copy(); T=mh.macro(g,age,mus,wt); mh.apply(V,T); mh.apply(V,mh.expand(D)); return V
def tris(fs,fv,fu):
    o=0; T=[];Tu=[]
    if np.isscalar(fs): fs=np.full(len(fv)//fs,fs)
    fs=np.asarray(fs,int); c=np.concatenate([[0],np.cumsum(fs)]).astype(int)
    for i,n in enumerate(fs):
        q=c[i]
        for k in range(1,n-1): T.append((fv[q],fv[q+k],fv[q+k+1])); Tu.append((fu[q],fu[q+k],fu[q+k+1]))
    return np.array(T),np.array(Tu)
def weld(P,T,UV,Tu):
    key=T.reshape(-1).astype(np.int64)*1000003+Tu.reshape(-1); u,inv=np.unique(key,return_inverse=True); vi=np.zeros(len(u),int); ui=np.zeros(len(u),int); vi[inv]=T.reshape(-1); ui[inv]=Tu.reshape(-1)
    return P[vi],UV[ui],inv.reshape(-1,3),vi
def normals(P,T):
    n=np.zeros_like(P); f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3): np.add.at(n,T[:,k],f)
    return n/np.maximum(1e-9,np.linalg.norm(n,axis=1,keepdims=True))
if __name__=='__main__':
    m,a=mh.base(); fv=a['faceVerts'].reshape(-1,4); fu=a['faceUVs'].reshape(-1,4); uv=a['uvs'].reshape(-1,2)
    cat=json.load(open(mh.A+'catalog.json')); jobs=[]
    Bs={0:body(0,35,.5,.5),1:body(1,35,.5,.5)}
    T4=np.concatenate([fv[:,[0,1,2]],fv[:,[0,2,3]]]); U4=np.concatenate([fu[:,[0,1,2]],fu[:,[0,2,3]]])
    J=[]; blob=bytearray()
    def put(x,t): 
        x=np.asarray(x,t); o=len(blob); blob.extend(x.tobytes()); blob.extend(b'\0'*((4-len(blob)%4)%4)); return [o,int(x.size)]
    def mesh(P,T,UV,Tu,tex,alpha):
        p,u,t,_=weld(P,T,UV,Tu); n=normals(p,t); return dict(p=put(p*.1,'<f4'),n=put(n,'<f4'),u=put(u,'<f4'),i=put(t,'<u4'),tex=tex,alpha=alpha)
    skin={0:'skin_middleage_asian_female.jpg',1:'skin_middleage_asian_male.jpg'}
    bm={s:mesh(Bs[s],T4,uv,U4,skin[s],0) for s in Bs}
    items=[('hair',h) for h in cat['hair']]+[('outfit',o) for o in cat['outfits']]
    for kind,h in items:
        s=1 if 'Male' in h['tags'] or h['id'].startswith('male') or '_male' in h['id'] or 'suit_with' in h['id'] or 'dinner' in h['id'] else 0
        f=h['file'].replace('proxies/','').replace('.pack',''); mm,aa,P,R,W=mh.proxy(f,Bs[s]); t,tu=tris(aa['faceSizes'],aa['faceVerts'].astype(int),aa['faceUVs'].astype(int))
        J.append(dict(id=h['id'],kind=kind,body=s,dele=None,m=mesh(P,t,aa['uvs'].reshape(-1,2),tu,h['material']['diffuse'],1 if h['material']['alpha']!='opaque' else 0),nv=len(P)))
    json.dump(dict(bodies=bm,items=J),open(OUT+'j.json','w')); open(OUT+'b.bin','wb').write(blob); print(len(J),len(blob)/1e6,'MB'); print([(j['id'],j['nv']) for j in J])

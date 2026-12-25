# 人物本體不穿模：乾淨剪裁、衣服推到皮膚外、藏住衣服底下的皮膚、頭髮不插進衣服、鏡腳收進頭髮
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
def cut(P,T,uv,Tu,W,M,f):
    """沿 f=0 把面切開，只留 f>0 的一邊（邊緣平整）"""
    P=[np.asarray(P,'f8')];uv=[np.asarray(uv,'f8')];W=[W];M={k:[v] for k,v in M.items()}; F=np.asarray(f,'f8'); s=F>0; n0=len(P[0]);u0=len(uv[0]); k=s[T].sum(1); full=k==3; mix=np.where((k>0)&(k<3))[0]; NT=[];NU=[]; vk={};uk={}; A=[];B=[];UA=[];UB=[];R=[];UR=[]
    def mid(a,b,ua,ub):
        t=F[a]/(F[a]-F[b])
        if a>b: q=(b,a)
        else: q=(a,b)
        if q not in vk: vk[q]=n0+len(A); A.append(a);B.append(b);R.append(t)
        u=(ua,ub) if ua<ub else (ub,ua)
        if (u,q) not in uk: uk[(u,q)]=u0+len(UA); UA.append(ua);UB.append(ub);UR.append(t)
        return vk[q],uk[(u,q)]
    for i in mix:
        a=T[i];u=Tu[i]; o=[]
        for j in range(3):
            j2=(j+1)%3
            if s[a[j]]: o.append((a[j],u[j]))
            if s[a[j]]!=s[a[j2]]: o.append(mid(a[j],a[j2],u[j],u[j2]))
        for j in range(1,len(o)-1): NT.append((o[0][0],o[j][0],o[j+1][0])); NU.append((o[0][1],o[j][1],o[j+1][1]))
    if A:
        A=np.array(A);B=np.array(B);R=np.array(R)[:,None]; l=lambda X:X[A]*(1-R)+X[B]*R; P.append(l(P[0]));W.append(l(W[0])); 
        for q in M: M[q].append(l(M[q][0]))
        UA=np.array(UA);UB=np.array(UB);UR=np.array(UR)[:,None]; uv.append(uv[0][UA]*(1-UR)+uv[0][UB]*UR)
    T2=np.vstack([T[full]]+([np.array(NT,int)] if NT else [])); U2=np.vstack([Tu[full]]+([np.array(NU,int)] if NU else []))
    return np.vstack(P),T2,np.vstack(uv),U2,np.vstack(W),{q:np.vstack(v) for q,v in M.items()}
def cutpart(s,name,fn):
    for p in s.parts:
        if p['name']==name: p['P'],p['T'],p['UV'],p['Tu'],p['W'],p['M']=cut(p['P'],p['T'],p['UV'],p['Tu'],p['W'],p['M'],fn(p['P'])); p.pop('N',None)
class Near:
    """最近的表面點、法線、內外（正=外面）"""
    def __init__(s,P,T):
        import bpy; from mathutils.bvhtree import BVHTree
        s.b=BVHTree.FromPolygons([tuple(map(float,p)) for p in P],[tuple(int(x) for x in t) for t in T]); s.P=P;s.T=T
        from build import vnorm; s.N=vnorm(P,T)
    def q(s,Q):
        L=np.zeros((len(Q),3));N=np.zeros((len(Q),3));D=np.zeros(len(Q));I=np.zeros(len(Q),int)
        for i,p in enumerate(Q):
            l,n,k,d=s.b.find_nearest(tuple(map(float,p))); L[i]=l;I[i]=k;D[i]=d
        t=s.T[I]; w=np.linalg.norm(s.P[t]-L[:,None],axis=2); w=1/(w+1e-4); w/=w.sum(1,keepdims=True); N=(s.N[t]*w[...,None]).sum(1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        S=np.sign(((Q-L)*N).sum(1)); return L,N,D*np.where(S==0,1,S),I
    def ray(s,p,d,far): h=s.b.ray_cast(tuple(map(float,p)),tuple(map(float,d)),far); return h[3] if h[0] is not None else None
def adj(n,T):
    a=np.concatenate([T[:,0],T[:,1],T[:,2],T[:,1],T[:,2],T[:,0]]); b=np.concatenate([T[:,1],T[:,2],T[:,0],T[:,0],T[:,1],T[:,2]]); m=coo_matrix((np.ones(len(a)),(a,b)),(n,n)).tocsr(); m.data[:]=1; return m
def smooth(m,X,k,mask=None,a=.6):
    d=np.asarray(m.sum(1)).ravel(); d=np.maximum(d,1)
    X=X.copy()
    for _ in range(k):
        Y=(m@X)/(d[:,None] if X.ndim>1 else d); f=a if mask is None else (a*mask[:,None] if X.ndim>1 else a*mask); X=X*(1-f)+Y*f
    return X
def weld(P): 
    _,i,v=np.unique(np.round(P,3),axis=0,return_index=True,return_inverse=True); return i,v.reshape(-1)
def cloth(s): return [p for p in s.parts if p.get('cloth') or p['name'].startswith('outfit_') or p['name'] in('dress','waist','shirt','inner','sl')]
def skinmesh(s):
    from build import tri4
    a=s.a; fv=a['faceVerts'].reshape(-1,4).astype(int); r=a['regions']; ok=(fv<13380).all(1)&(r[fv]!=255).all(1); return s.V,tri4(fv[ok])
def softshoulder(s,k=9):
    """肩膀腋下的權重抹順（皮膚和衣服用同一套，才不會一個動一個不動）"""
    from build import tri4
    fv=s.a['faceVerts'].reshape(-1,4).astype(int); A=adj(len(s.V),tri4(fv)); f=np.zeros(len(s.V))
    for sd in('.L','.R'): a=s.J['upperarm01'+sd+'____head']; d=np.linalg.norm((s.V-a)*[1,.85,1],axis=1); f=np.maximum(f,np.clip((1.75-d)/.7,0,1))
    W=smooth(A,s.W.astype('f8'),k,f,.7); return (W/W.sum(1,keepdims=True)).astype('f4')
def under(s,a,b,m=.035):
    """a 是裡面那層：不准從 b 底下穿出來"""
    P,T=outer(s,lambda p:p['name']==b); nr=Near(P,T); i,v=weld(P); E=np.sort(np.vstack([v[T][:,[0,1]],v[T][:,[1,2]],v[T][:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True); bd=np.isin(v,np.unique(u[c==1])); eT=bd[T].sum(1)>=2
    for p in s.parts:
        if p['name']!=a: continue
        us=np.unique(p['T']); L,N,d,I=nr.q(p['P'][us]); g=(d>-m)&(np.abs(d)<.30)&~eT[I]; Q=p['P'].copy(); Q[us[g]]=(L-N*m)[g]; p['P']=Q; print(a,'收到',b,'底下',int(g.sum()))
def hidecloth(s,far=.45):
    """被外層蓋住的內層（襯衫壓在外套下、袖口的內摺）直接拿掉，兩層才不會互相穿出來"""
    from scipy.sparse.csgraph import connected_components
    C=cloth(s); off=0;PP=[];TT=[];ow=[]
    for i,p in enumerate(C): PP.append(p['P']);TT.append(p['T']+off);ow.append(np.full(len(p['T']),i));off+=len(p['P'])
    P=np.vstack(PP);T=np.vstack(TT); _,v=weld(P); n=v.max()+1; Q=np.zeros((n,3)); Q[v]=P; Tw=v[T]; A=adj(n,Tw); nc,lab=connected_components(A,False); us=np.unique(Tw); SV,ST=skinmesh(s); ns=Near(SV,ST); _,SN,_,_=ns.q(Q[us]); NN=np.zeros((n,3)); NN[us]=SN; cnt=np.bincount(lab[us],minlength=nc); L=[k for k in range(nc) if cnt[k]>=60]; cov=np.zeros(n,bool)
    B={k:Near(Q,Tw[lab[Tw[:,0]]==k]) for k in L}
    def hit(b,q,d,a,f): h=b.ray(q+d*a,d,f-a); return h is not None
    def test(b,idx,a,f):
        o=np.zeros(len(idx),bool)
        for j,i in enumerate(idx):
            d=NN[i]; t=np.cross(d,[0,1,.02]); t/=np.linalg.norm(t)+1e-9; u=np.cross(d,t); o[j]=sum(hit(b,Q[i],(e/np.linalg.norm(e)),a,f) for e in(d,d+t*.35,d-t*.35,d+u*.35,d-u*.35))>=4
        return o
    for a in L:
        ia=us[lab[us]==a]; o=test(B[a],ia,.02,.30); cov[ia[o]]=1; k1=o.sum(); k2=0
        for b in L:
            if a==b: continue
            lo,hi=Q[us[lab[us]==b]].min(0)-.4,Q[us[lab[us]==b]].max(0)+.4; j=ia[((Q[ia]>lo)&(Q[ia]<hi)).all(1)]
            if len(j)<8: continue
            l,N,d,_=B[b].q(Q[j]); nr=np.abs(d)<.30; sg=np.sign(((Q[j]-l)*NN[j]).sum(1))
            if nr.sum()<8 or np.median(sg[nr])>=0: continue
            o=test(B[b],j,-.07,far); cov[j[o]]=1; k2+=o.sum()
        if k1 or k2: print('  布片',a,'點',len(ia),'內摺',k1,'被外層蓋住',k2)
    ik=1-cov.astype(float)[v]; o=0
    for p in C: k=len(p['P']); p['inkv']=ik[o:o+k]; o+=k
    unc=(~cov).astype(float); unc[np.setdiff1d(np.arange(n),us)]=0; cov=cov&~(np.asarray(A@unc).ravel()>0); g=~cov[Tw].all(1); g[np.isin(lab[Tw[:,0]],L,invert=True)]=1; o=0
    for p in C: k=len(p['T']); q=g[o:o+k]; p['T'],p['Tu']=p['T'][q],p['Tu'][q]; o+=k
    print('拿掉看不到的內層',int((~g).sum()),'面')
def dress(s,m=.045,arm=0,cuff=0):
    """衣服：接縫焊起來、肩膀腋下的權重抹順、小零件跟著布走、全部推到皮膚外面"""
    C=cloth(s)
    if not C: return
    from scipy.sparse.csgraph import connected_components
    off=0;PP=[];TT=[];WW=[]
    for p in C: PP.append(p['P']);TT.append(p['T']+off);WW.append(p['W']);off+=len(p['P'])
    P=np.vstack(PP);T=np.vstack(TT);W=np.vstack(WW).astype('f8'); i,v=weld(P); n=len(i); Q=P[i]; U=np.zeros((n,W.shape[1])); c=np.bincount(v,minlength=n)[:,None]; used=np.zeros(len(P),bool); used[np.unique(T)]=1
    np.add.at(U,v,W*used[:,None]); cu=np.bincount(v,weights=used.astype(float),minlength=n)[:,None]; U=np.where(cu>0,U/np.maximum(cu,1),W[i]); Tw=v[T]; g=(Tw[:,0]!=Tw[:,1])&(Tw[:,1]!=Tw[:,2])&(Tw[:,0]!=Tw[:,2]); Tw=Tw[g]; A=adj(n,Tw)
    nc,lab=connected_components(A,False); us=np.zeros(n,bool); us[np.unique(Tw)]=1; ext=np.zeros(nc); cen=np.zeros((nc,3)); J=s.J
    for k in np.unique(lab[us]): q=Q[(lab==k)&us]; ext[k]=(q.max(0)-q.min(0)).max(); cen[k]=q.mean(0)
    big=(ext[lab]>=.75)&us
    # 小零件（鈕扣…）整塊跟著旁邊的布
    if big.any():
        tr=cKDTree(Q[big]); bi=np.where(big)[0]
        for k in np.unique(lab[us&~big]): 
            j=np.where((lab==k)&us)[0]; d,q=tr.query(Q[j].mean(0)[None],8); U[j]=U[bi[q[0]]].mean(0)
    for sd in('.L','.R'):  # 袖口整圈跟著前臂
        w=J['wrist'+sd+'____head']; e=J['lowerarm02'+sd+'____head']
        for k in np.unique(lab[us]):
            if ext[k]<2 and np.linalg.norm(cen[k]-w)<1.6: print('  靠手腕的零件',sd,'大小 %.2f 距離 %.2f'%(ext[k],np.linalg.norm(cen[k]-w)),cen[k].round(2))
            if ext[k]<1.7 and np.linalg.norm(cen[k]-w)<.95: j=np.where((lab==k)&us)[0]; U[j]=0; U[j,s.kid['lowerarm02'+sd]]=1; print('袖口零件',sd,len(j))
    f=np.zeros(n)
    for sd in('.L','.R'): 
        a=J['upperarm01'+sd+'____head']; d=np.linalg.norm((Q-a)*[1,.85,1],axis=1); f=np.maximum(f,np.clip((1.75-d)/.7,0,1))
    f[~big]=0
    if arm:  # 抹順後，同一個位置的裡外層用同一套權重
        U=smooth(A,U,arm,np.where(big,f,0),.7); j=np.where(us)[0]; tr=cKDTree(Q[j]); nb=tr.query_ball_point(Q[j],.26); G=np.array([U[j[q]].mean(0) for q in nb]); U[j]=U[j]*(1-f[j,None])+G*f[j,None]
    if cuff:
        for sd in('.L','.R'):
            for b,bi in s.kid.items():
                if b.endswith(sd) and (b.startswith('wrist') or b.startswith('finger')): U[:,s.kid['lowerarm02'+sd]]+=U[:,bi]; U[:,bi]=0
    U/=U.sum(1,keepdims=True)
    # 推到皮膚外
    SV,ST=skinmesh(s); nr=Near(SV,ST); D=np.zeros((n,3)); j=np.where(us)[0]; L,N,sd_,_=nr.q(Q[j]); need=(sd_<m)&(np.abs(sd_)<.6); a=np.where(need,m-sd_,0.); tr=cKDTree(Q[j]); nb=tr.query_ball_point(Q[j],.24); a1=np.array([a[q].max() for q in nb]); a2=np.maximum(np.array([a1[q].mean() for q in nb]),a); D[j]=N*a2[:,None]; mg=a2; Q=Q+D; print('衣服推出皮膚',int(need.sum()),'最大 %.2f'%mg.max())
    o=0
    for p in C: k=len(p['P']); vi=v[o:o+k]; p['P']=np.where(used[o:o+k,None],Q[vi],p['P']); p['W']=U[vi].astype('f4'); o+=k
def covered(s,far=.9,ring=0,C=None):
    """皮膚往外看會先碰到衣服＝被蓋住；邊緣留幾圈"""
    from build import tri4
    C=C or cloth(s); o=0;PP=[];TT=[]
    for p in C: PP.append(p['P']);TT.append(p['T']+o);o+=len(p['P'])
    nr=Near(np.vstack(PP),np.vstack(TT)); SV,ST=skinmesh(s); idx=np.unique(ST); r=s.a['regions']; idx=idx[~np.isin(r[idx],(0,1))|(s.V[idx][:,1]<s.J['neck01____head'][1]+.4)]; cv=np.zeros(len(SV),bool); N=s.N
    for i in idx:
        n=N[i]; t=np.cross(n,[0,1,0.02]); t/=np.linalg.norm(t)+1e-9; b=np.cross(n,t); h=0
        for d in(n,n+t*.45,n-t*.45,n+b*.45,n-b*.45): h+=nr.ray(SV[i]-n*.02,d/np.linalg.norm(d),far) is not None
        cv[i]=h>=4
    A=adj(len(SV),ST); isx=np.zeros(len(SV)); isx[idx]=1; deg=np.maximum(np.asarray(A@isx).ravel(),1)
    for _ in range(3): cv=cv|((np.asarray(A@cv.astype(float)).ravel()/deg>.70)&(isx>0))
    for _ in range(ring): cv=cv&~((A@(~cv).astype(float))*0+(A@((~cv)&np.isin(np.arange(len(SV)),idx)).astype(float))>0)
    # 領口附近多留幾圈：從上面、側面看得到領子裡的脖子
    c=s.J['neck01____head']; nk=(SV[:,1]>c[1]-.30)&(np.hypot(SV[:,0]-c[0],SV[:,2]-c[2])<1.25); ex=cv.copy()
    for _ in range(3): ex=ex&~(np.asarray(A@((~ex)&(isx>0)).astype(float)).ravel()>0)
    out=np.where(nk,ex,cv)
    if s.c.get('armskin') is not None:  # 短袖：手肘附近的皮膚留著，彎手肘才不會露出缺口
        a=s.J['upperarm01.L____head'];b=s.J['lowerarm01.L____head']; q=np.where(SV[:,:1]<0,np.array([[-1,1,1]]),1)*SV-a; t=(q@(b-a))/((b-a)@(b-a)); out=out&~((t>s.c['armskin'])&(np.abs(SV[:,0])>a[0]+.3))
    return out
def hideskin(s,**k):
    raw=covered(s,**{**k,'ring':0}); s._ink=1-raw.astype(float); cv=covered(s,**k); n=0
    # 衣服蓋著的皮膚往裡收一點：手腕、脖子彎的時候不會從袖口、領口頂出來
    SV,ST=skinmesh(s); A=adj(len(SV),ST); mm=smooth(A,raw.astype(float),2,None,.6); dd=np.clip((mm-.30)/.60,0,1)*s.c.get('tuckin',.085); V2=s.V-s.N*dd[:,None]
    for p in s.parts:
        if p.get('skin') and p['name'] in('trunk','hand','face'): p['P']=V2
    for p in s.parts:
        if p.get('skin') and p['name'] in('trunk','hand','face'): g=~cv[p['T']].all(1); n+=(~g).sum(); p['T'],p['Tu']=p['T'][g],p['Tu'][g]
    from scipy.sparse.csgraph import connected_components
    B=[p for p in s.parts if p.get('skin') and p['name'] in('trunk','hand','face')]; T=np.vstack([p['T'] for p in B]); nc,lab=connected_components(adj(len(s.V),T),False); c=np.bincount(lab[T[:,0]],minlength=nc); k=0
    for p in B: g=c[lab[p['T'][:,0]]]>=90; k+=(~g).sum(); p['T'],p['Tu']=p['T'][g],p['Tu'][g]
    print('藏住皮膚面',n,'拿掉孤立小塊',k)
def outer(s,names): 
    o=0;PP=[];TT=[]
    for p in s.parts:
        if names(p): PP.append(p['P']);TT.append(p['T']+o);o+=len(p['P'])
    return np.vstack(PP),np.vstack(TT)
def hairclear(s,name='hair',m=.10,y=None,blend=1.1,extra=(),follow=True):
    """長髮：垂到肩膀的部分推到衣服外面，並且跟著身體而不是跟著頭"""
    CP,CT=outer(s,lambda p:p in cloth(s) or p['name'] in extra); nr=Near(CP,CT); SV,ST=skinmesh(s); ns=Near(SV,ST); CW=np.vstack([p['W'] for p in s.parts if p in cloth(s) or p['name'] in extra]); 
    for p in s.parts:
        if p['name']!=name: continue
        P=p['P']; us=np.unique(p['T']); y0=y if y is not None else s.lm()['chin'][1]; j=us[P[us][:,1]<y0+.2]; i,v=weld(P); T=v[p['T']]; A=adj(len(i),T); Q=P[i].copy(); jj=np.unique(v[j])
        for it in range(4):
            D=np.zeros_like(Q); L,N,d,I=nr.q(Q[jj]); nd=(d<m)&(np.abs(d)<1.0); D[jj[nd]]=(L+N*m-Q[jj])[nd]; L,N,d2,_=ns.q(Q[jj]+D[jj]); nd2=(d2<m*.6)&(np.abs(d2)<.8); D[jj[nd2]]+=(L+N*m*.6-Q[jj]-D[jj])[nd2]; mg=np.linalg.norm(D,axis=1)
            if it<3: S=smooth(A,D,3,None,.6); D=np.where((mg>0)[:,None],np.where((np.linalg.norm(S,axis=1)>mg)[:,None],S,D),S*(Q[:,1]<y0+.4)[:,None])
            Q+=D
        print(name,'推出衣服',int((mg>1e-4).sum()),'最後最大 %.3f'%mg.max()); p['P']=Q[v]
        if follow:
            W=p['W'].astype('f8'); f=np.clip((y0-P[:,1])/blend,0,1); f=f*f*(3-2*f); tr=cKDTree(CP); d,q=tr.query(p['P'],12); w=1/(d+.15)**2; w/=w.sum(1,keepdims=True); B=(CW[q]*w[...,None]).sum(1); H=s.rigid(P,'head'); up=np.clip((P[:,1]-(y0-.0))/.3,0,1)[:,None]; W=H*(1-f[:,None])+B*f[:,None]; U=np.zeros((len(i),W.shape[1])); np.add.at(U,v,W); U/=np.bincount(v,minlength=len(i))[:,None]; U=smooth(A,U,4,None,.6); p['W']=(U/U.sum(1,keepdims=True))[v].astype('f4')
def hang(s,names,y0,k,y1=None):
    """把垂得太低的髮尾往上收：y0 以下的長度乘 k"""
    for p in s.parts:
        if p['name'] in names: y=p['P'][:,1]; p['P']=p['P'].copy(); p['P'][:,1]=np.where(y<y0,y0+(y-y0)*k,y)
def bindc(s,P,k=6):
    """跟著最近的布走"""
    C=cloth(s); CP=np.vstack([p['P'][np.unique(p['T'])] for p in C]); CW=np.vstack([p['W'][np.unique(p['T'])] for p in C]); d,q=cKDTree(CP).query(P,k); w=1/(d+.05)**2; w/=w.sum(1,keepdims=True); W=(CW[q]*w[...,None]).sum(1); return W/W.sum(1,keepdims=True)
def tuck(s,path,rad,k=.45,r=1.25):
    """領口的布收進帽子／領子的管子裡，不要在表面打架"""
    path=np.asarray(path); a=path; b=np.roll(path,-1,0); n=0
    for p in cloth(s):
        Q=p['P']; best=np.full(len(Q),9.); c=np.zeros_like(Q); R=np.zeros(len(Q))
        for i in range(len(a)):
            d=b[i]-a[i]; t=np.clip(((Q-a[i])@d)/(d@d+1e-9),0,1); q=a[i]+t[:,None]*d; e=np.linalg.norm(Q-q,axis=1); g=e<best; best[g]=e[g]; c[g]=q[g]; R[g]=rad[i]
        f=np.clip((r*R-best)/(.45*R+1e-6),0,1); f=f*f*(3-2*f); p['P']=Q+(c-Q)*(f*(1-k))[:,None]; n+=(f>0).sum()
    print('領口收進去',n)
def over(s,name,pts,wid,tex,off=.09,th=.35,n=9,extra=(),**k):
    """帶子順著身體表面走（可以繞過肩膀到背後）"""
    from kit import tube,addg
    P=np.array([p[:3] for p in pts],'f8'); w=np.array([p[3] if len(p)>3 else 1 for p in pts],'f8')*wid; u=np.linspace(0,len(P)-1,(len(P)-1)*n+1); i=np.minimum(u.astype(int),len(P)-2); f=(u-i)[:,None]; g=P[i]*(1-f)+P[i+1]*f; r=w[i]*(1-f[:,0])+w[i+1]*f[:,0]
    CP,CT=outer(s,lambda p:p in cloth(s) or p['name'] in extra); SV,ST=skinmesh(s); nr=Near(np.vstack([CP,SV]),np.vstack([CT,ST+len(CP)]))
    L,N,d,_i=nr.q(g); g=L+N*off
    for it in range(26):
        for _ in range(2): h=g.copy(); h[1:-1]=(g[:-2]+2*g[1:-1]+g[2:])/4; g=h
        L,N,d,_i=nr.q(g); g=np.where((d<off)[:,None],g+N*(off-d)[:,None],np.where((d>off*1.8)[:,None],g-N*((d-off*1.8)*.3)[:,None],g))
    for _ in range(3): h=g.copy(); h[1:-1]=(g[:-2]+2*g[1:-1]+g[2:])/4; g=h
    L,N,d,_i=nr.q(g)
    for _ in range(8): N[1:-1]=(N[:-2]+2*N[1:-1]+N[2:])/4; N/=np.linalg.norm(N,axis=1,keepdims=True)
    print(name,'離表面最近 %.3f'%d.min()); G=tube(g,r,8,th,N); addg(s,name,G,tex,cl=1,**k); return g,N
def temples(s,p0,r,k,hair=('hair','curl','cap'),far=1.6):
    """鏡腳：往後直走，一進頭髮就收在裡面，不會再從外面冒出來"""
    from kit import tube
    HP,HT=outer(s,lambda p:p['name'] in hair); nr=Near(HP,HT); G=[]
    for q in p0:
        sx=np.sign(q[0]); q=np.array(q,'f8'); x=abs(q[0]); st=.05*k; Z=q[2]-np.arange(1,int(far*k/st))*st; H=[]
        for z in Z:
            v=[]
            for dy in(-1.2,0,1.2): h=nr.ray([sx*6,q[1]+dy*r,z],[-sx,0,0],6); v.append(6-h if h is not None else -1)
            H.append(min(v))
        H=np.array(H); ok=H>x*.45; f=next(i for i in range(len(H)) if ok[i:i+9].all()); e=f+8; xe=min(x,H[e]-r*2.5-.05); m=np.arange(0,1.0001,.1); Q=np.stack([sx*(x+(xe-x)*m),np.full(len(m),q[1]),q[2]+(Z[e]-q[2])*m],1)
        w=[abs(p[0])+r*1.6>np.interp(-p[2],-Z,H) for p in Q]; print('鏡腳 頭髮起點 %.2f 終點 x %.2f 頭髮 %.2f 尾端在裡面'%(q[2]-Z[f],xe,H[e]),not w[-1],not w[-2]); G.append(tube(Q,r,6))
    return G
def dropnear(s,name,Q,d):
    """拿掉跟眼鏡框撞在一起的捲子"""
    from scipy.sparse.csgraph import connected_components
    for p in s.parts:
        if p['name']!=name: continue
        nc,lab=connected_components(adj(len(p['P']),p['T']),False); e,_=cKDTree(Q).query(p['P']); bad=np.unique(lab[e<d]); g=~np.isin(lab[p['T'][:,0]],bad); p['T'],p['Tu']=p['T'][g],p['Tu'][g]; print('拿掉捲子',len(bad))
def dropsmall(P,T,Tu,n,at=None,size=.4):
    from scipy.sparse.csgraph import connected_components
    i,v=weld(P); nc,lab=connected_components(adj(len(i),v[T]),False); c=np.bincount(lab[v[T[:,0]]],minlength=nc); g=c[lab[v[T[:,0]]]]>=n
    if at is not None:  # 袖口上浮著的鈕扣
        L=lab[v[T[:,0]]]
        for k in np.unique(L): q=P[T[L==k]].reshape(-1,3); g[L==k]&=not((q.max(0)-q.min(0)).max()<size and min(np.linalg.norm(q.mean(0)-a) for a in at)<1.8)
        print('拿掉袖口鈕扣',int((~g).sum()),'面')
    return T[g],Tu[g]

# 頭髮、眉毛、眼鏡、首飾等手工部件
import numpy as np, cv2, mh, paint, fit
from build import *
def solid(h,n=8): return np.full((n,n,3),(hexc(h)*255).astype('u1'),'u1')
def dyed(tex,col,hi=None,gain=1.0,R=4,alpha=True,size=768):
    """髮片：拿灰階染色，再厚塗"""
    im=imread(tex,True); im=cv2.resize(im,(size,size),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(im[...,:3].copy(),cv2.COLOR_BGR2GRAY).astype('f4')/255; m=im[...,3]>90; lo,hi_=np.percentile(g[m],[4,97]); g=np.clip((g-lo)/(hi_-lo),0,1)**(1/gain); c0=hexc(col); c1=hexc(hi) if hi else np.clip(c0*1.9+.08,0,1); o=c0*(1-g[...,None])+c1*g[...,None]; o8=(o*255).astype('u1'); fill=cv2.inpaint(cv2.resize(o8,(size//4,size//4)),(cv2.resize(m.astype('u1'),(size//4,size//4))==0).astype('u1'),3,cv2.INPAINT_TELEA); fill=cv2.resize(fill,(size,size)); o8=np.where(m[...,None],o8,fill); o8=paint.kuwahara(o8,R,60,1.6)
    return np.dstack([o8,np.where(im[...,3]>110,255,0).astype('u1')]) if alpha else o8
def tube(path,rad,seg=8,flat=1.0,nor=None,cap=True,tw=0):
    """沿路徑的管（rad 可漸細），nor=壓扁方向"""
    path=np.asarray(path,'f8'); n=len(path); rad=np.broadcast_to(np.asarray(rad,'f8'),(n,)); t=np.gradient(path,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9
    if nor is None:
        u=np.cross(t[0],[0,1,0.01]); u/=np.linalg.norm(u)+1e-9; Us=[u]
        for i in range(1,n): u=u-t[i]*(u@t[i]); u/=np.linalg.norm(u)+1e-9; Us.append(u)
        Us=np.array(Us)
    else: N=np.broadcast_to(np.asarray(nor,'f8'),(n,3)); Us=np.cross(t,N); Us/=np.linalg.norm(Us,axis=1,keepdims=True)+1e-9
    Vs=np.cross(Us,t); a=np.arange(seg)/seg*2*np.pi; P=[];UV=[]
    for i in range(n):
        aa=a+tw*i; P.append(path[i]+rad[i]*(np.cos(aa)[:,None]*Us[i]+np.sin(aa)[:,None]*Vs[i]*flat)); UV.append(np.stack([a/(2*np.pi),np.full(seg,i/(n-1))],1))
    P=np.concatenate(P);UV=np.concatenate(UV); T=[]
    for i in range(n-1):
        for j in range(seg): p=i*seg+j;q=i*seg+(j+1)%seg; T+=[(p,q,p+seg),(q,q+seg,p+seg)]
    if cap:
        o=len(P); P=np.vstack([P,path[0],path[-1]]); UV=np.vstack([UV,[.5,0],[.5,1]])
        for j in range(seg): T+=[(o,(j+1)%seg,j),(o+1,(n-1)*seg+j,(n-1)*seg+(j+1)%seg)]
    T=np.array(T); 
    # 面朝外
    c=P.mean(0); 
    return P,T,UV
def orient(P,T):
    f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); v=(P[T].mean(1)*f).sum()  # 體積正負
    return T if v>0 else T[:,[0,2,1]]
def sphere(c,r,nu=12,nv=8,sq=(1,1,1),rot=None):
    P=[];UV=[]
    for i in range(nv+1):
        th=np.pi*i/nv
        for j in range(nu+1): ph=2*np.pi*j/nu; P.append((np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph))); UV.append((j/nu,i/nv))
    P=np.array(P)*np.asarray(sq); T=[]
    if rot is not None: P=P@np.asarray(rot).T
    for i in range(nv):
        for j in range(nu): a=i*(nu+1)+j; b=a+nu+1; T+=[(a,a+1,b),(a+1,b+1,b)]
    P=P*r+np.asarray(c); return P,np.array(T),np.array(UV)
def merge(L):
    P=[];T=[];U=[];o=0
    for p,t,u in L: P.append(p);T.append(t+o);U.append(u);o+=len(p)
    return np.concatenate(P),np.concatenate(T),np.concatenate(U)
def addg(s,name,g,tex,bone=None,skin=False,**k):
    P,T,U=g; T=orient(P-P.mean(0),T) if k.pop('ori',True) else T
    if bone: W=s.rigid(P,bone); M={}
    elif k.pop('cl',0): W=fit.bindc(s,P); M={}; k.pop('kn',0);k.pop('only',0)
    else: W,M=s.bind(P,k.pop('kn',5),k.pop('only',None))
    s.add(name,P,T,U,T,tex,W,M,**k)
def skinpt(s,x,y,only=None):
    """臉部座標 (x,y)（以兩眼間距為單位）→ 臉表面的點與法線"""
    e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); p=e+np.array([x,y,0])*k; r=s.a['regions']; idx=s.__dict__.setdefault('_fi',np.where((np.arange(19158)<13380)&((r==0)|(r==1)))[0]); Q=s.V[idx]; f=s.N[idx][:,2]>.05; d=((Q[f][:,:2]-p[:2])**2).sum(1)-Q[f][:,2]*0; j=np.argsort(d)[:14]; q=idx[f][j]; z=s.V[q][:,2]; fr=z>z.max()-.35*k; q=q[fr]; dd=((s.V[q][:,:2]-p[:2])**2).sum(1); w=1/(dd+1e-4); w/=w.sum(); return np.array([p[0],p[1],(s.V[q][:,2]*w).sum()]),(lambda n:n/np.linalg.norm(n))((s.N[q]*w[:,None]).sum(0))
def brows(s,col,pts,th=.075,flat=.45,lift=.02,hi=None,sym=True,n=11,ink=.7):
    """粗眉：pts=[(x,y,粗細)…] 由內而外（以兩眼間距為單位）"""
    k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); G=[]
    from numpy import interp
    p=np.array(pts,'f8'); t=np.linspace(0,1,len(p)); u=np.linspace(0,1,n); X,Y,R=[interp(u,t,p[:,i]) for i in range(3)]
    for sd in((1,-1) if sym else (1,)):
        Q=[];N=[]
        for x,y in zip(X,Y): a,b=skinpt(s,x*sd,y); Q.append(a+b*lift*k); N.append(b)
        G.append(tube(np.array(Q),R*th/.075*k*.075,8,flat,np.array(N)))
    c=np.zeros((64,32,3),'f4')+hexc(col); g=paint.brush_noise(32,64,3,16,3,500,1.57); c=c*(.72+.6*g[...,None]) if hi is None else c*(1-g[...,None]*.6)+hexc(hi)*g[...,None]*.6
    addg(s,'brow',merge(G),(np.clip(c,0,1)*255).astype('u1'),kn=6,width=40,ink=ink)
def strands_tex(col,hi,w=64,h=128,seed=2):
    g=paint.brush_noise(w,h,seed,46,4,900,1.57); g=np.clip((g-.25)*1.7,0,1)[...,None]; return (np.clip(hexc(col)*(1-g)+hexc(hi)*g,0,1)*255).astype('u1')
def gold(w=16,h=16): 
    y=np.linspace(0,1,h)[:,None]; c=np.array([[.18,.52,.80]]); return (np.clip(np.stack([(.10+.55*np.abs(np.sin(y*9))*.5),(.42+.42*np.abs(np.sin(y*9))),(.72+.28*np.abs(np.sin(y*9)))],-1).repeat(w,1),0,1)*255).astype('u1')
def necklace(s,r=.05,drop=.55,y=.0,w=.62,tex=None,n=26,z=0,seg=7):
    """貼著胸口的項鍊"""
    c=s.J['neck01____head']; T=cKDTree(s.V[(np.arange(19158)<13380)]); P=[]
    for i in range(n):
        a=np.pi*2*i/n; x=np.sin(a)*w; zz=np.cos(a)*w; yy=c[1]+.22-(np.cos(a)*.5+.5)**2*drop+y; P.append([c[0]+x,yy,c[2]+zz*.9+.1])
    return np.array(P)
def torus(path,r,seg=7): 
    p=np.vstack([path,path[:1]]); return tube(p,r,seg,cap=False)
def eyes(s,iris='#3a1c12',size=1.18,sclera='#f3ead9',irisl='#7a4326',look=None):
    """自己畫的眼珠：大虹膜、反光點"""
    n=512; yy,xx=np.mgrid[0:n,0:n]/n; im=np.zeros((n,n,3),'f4')+hexc(sclera)
    for cx,cy in((.707,.298),(.29,.71)):
        d=np.hypot(xx-cx,yy-cy); r=.114*size; A=np.arctan2(yy-cy,xx-cx); sc=(np.clip((d-.19)/.12,0,1)*(d<.30))[...,None]; im=im*(1-sc*.35)+hexc('#b9836f')*sc*.35
        m=np.clip((r-d)/.006,0,1)[...,None]; q=np.clip(d/r,0,1)[...,None]; c=hexc(iris)*(1-(1-q)**1.2*.0)+0; c=hexc(iris)*(q**2)+hexc(irisl)*(1-q**2)*(.85+.3*np.sin(A*23)[...,None]*.5); up=np.clip(.5-(yy-cy)/r*.5,0,1)[...,None]; c=c*(1-up*.55); im=im*(1-m)+c*m
        rm=np.clip(1-np.abs(d-r*.97)/.012,0,1)[...,None]; im=im*(1-rm*.85)+hexc('#140a0a')*rm*.85
        p=np.clip((r*.45-d)/.005,0,1)[...,None]; im=im*(1-p)+hexc('#0a0607')*p
    s.eyec=im
    t=(np.clip(im,0,1)*255).astype('u1')
    P,T,uv,Tu,W,M,h=s.proxy('eyes_high-poly',None); c=uv[Tu].mean(1); ok=~((c[:,0]>.86)&(c[:,1]>.86)); T,Tu=T[ok],Tu[ok]
    M={a:b.copy() for a,b in M.items()}; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0])  # 眼皮一闔，眼球往裡縮，不從眼皮透出來
    for sd,sg in(('L',1),('R',-1)):
        g=P[:,0]*sg>0; d=np.where(g[:,None],(s.J['eye.'+sd+'____head']-P)*.30+[0,0,-.05*k],0); M['blink'+sd]=M.get('blink'+sd,np.zeros_like(P))+d; M['squint']=M.get('squint',np.zeros_like(P))+d*.45
    s.add('eye',P,T,uv,Tu,t,W,M,width=200,ink=0,gloss=1.,mat=.5)
    # 反光點：貼在眼珠前面的小片，跟著頭（不跟著眼珠轉）
def mouth(s,teeth='teeth_teeth_base',tcol='#efe3cf',gap=None,back=0.,tk=1.):
    t=imread('teeth_teeth_base.png'); t=cv2.resize(t,(512,512),interpolation=cv2.INTER_AREA).astype('f4')/255; g=t.mean(2,keepdims=True); red=(t[...,2:3]-t[...,1:2]>.12); o=np.where(red,t*np.array([.9,.85,1.05]),np.clip(g*1.35,0,1)*hexc(tcol)*1.05); o8=paint.kuwahara((np.clip(o,0,1)*255).astype('u1'),3,60)
    P,T,uv,Tu,W,M,h=s.proxy(teeth,None); k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); mo=s.lm()['mouth']; c=np.array([0,mo[1],P[:,2].mean()]); q=np.array([.84,.97,.93])*tk; P=c+(P-c)*q+[0,0,-(.03+back)*k]; M={a:b*q for a,b in M.items()}
    if gap: 
        ok=gap(P[T].mean(1)); T,Tu=T[ok],Tu[ok]
    s.add('teeth',P,T,uv,Tu,o8,W,M,width=170,ink=0,mat=.75)
    t=imread('tongue_tongue01.jpg'); us=np.unique(T); mg=np.abs(M['open'][:,1]) if 'open' in M else np.zeros(len(P)); lo=us[mg[us]>mg[us].max()*.45]; LP=P[lo]; LM={a:b[lo] for a,b in M.items()}; yt=np.percentile(LP[:,1],92); zf=LP[:,2].max()
    P,T,uv,Tu,W,M,h=s.proxy('tongue_tongue01',None); P=c+(P-c)*[.70,.55,.75]; ut=np.unique(T); P=P+[0,yt-.07*k-P[ut][:,1].max(),zf-.17*k-P[ut][:,2].max()]
    A_=np.stack([LP[:,2],np.ones(len(LP))],1); M={}  # 舌頭跟著下排牙齒走
    for a,b in LM.items():
        if np.abs(b).max()<1e-4: continue
        f=np.linalg.lstsq(A_,b,rcond=None)[0]; d=np.stack([P[:,2],np.ones(len(P))],1)@f; d[:,0]=0; M[a]=d
    s.add('tongue',P,T,uv,Tu,cv2.resize(t,(128,128)),W,M,width=60,ink=0,mat=.75)
def lashes(s,which='eyelashes_eyelashes01',col='#140c10',up=1):
    im=imread(which+'.png',True); im=cv2.resize(im,(256,256),interpolation=cv2.INTER_AREA); a=cv2.GaussianBlur(im[...,3],(0,0),.8); o=np.zeros_like(im); o[...,:3]=(hexc(col)*255).astype('u1'); o[...,3]=np.where(a>70,255,0); s.proxy(which,o,name='lash',width=190,ink=0,mat=.25)
def scalp(s,thr=.32,f='hair_short04',y0=None):
    P,*_=s.proxy(f,None); r=s.a['regions']; idx=np.where((np.arange(19158)<13380)&(r==0))[0]; d,_=cKDTree(P).query(s.V[idx]); return idx[d<thr]
def fps(P,n,seed=0):
    r=np.random.default_rng(seed); i=[int(r.integers(len(P)))]; d=np.linalg.norm(P-P[i[0]],axis=1)
    for _ in range(n-1): j=int(d.argmax()); i.append(j); d=np.minimum(d,np.linalg.norm(P-P[j],axis=1))
    return np.array(i)
def curls(s,col,hi,n=150,r=.27,seed=1,lift=.35,sq=.8,where=None,cap=True,ink=1.,jit=.18,f='hair_short04',grow=1.,width=128):
    """燙捲：一顆一顆的捲，長在髮帽表面"""
    P,T,uv,Tu,W,M,h=s.proxy(f,None); N=vnorm(P,T); C=s.J['head____head']+[0,.9*s.c.get('head',1.2),0]; N=np.where(((P-C)*N).sum(1)[:,None]<0,-N,N); k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; R=(P-e)/k
    ok=np.ones(len(P),bool) if where is None else where(R); P,N=P[ok],N[ok]; pk=fps(P,n,seed); rg=np.random.default_rng(seed); G=[]
    for j in pk:
        q=r*rg.uniform(1-jit,1+jit); nn=N[j]*.8+(P[j]-C)/np.linalg.norm(P[j]-C)*.4; nn/=np.linalg.norm(nn); t=np.cross(nn,[0,1,.1]); t/=np.linalg.norm(t)+1e-9; b=np.cross(nn,t); a=rg.uniform(0,6.28); R3=np.stack([t*np.cos(a)+b*np.sin(a),nn,b*np.cos(a)-t*np.sin(a)],1); p,tr,u=sphere([0,0,0],1,10,6,(1,sq,1)); rad=np.hypot(p[:,0],p[:,2]); an=np.arctan2(p[:,2],p[:,0]); u=np.stack([p[:,0]*.48+.5,p[:,2]*.48+.5],1); p=p*(1+.10*np.sin(rad*9+an))[:,None]; p=p@R3.T*q+P[j]*1+(P[j]-C)*(grow-1)+nn*q*lift; G.append((p,orient(p-p.mean(0),tr),u))
    h=160; yy,xx=(np.mgrid[0:h,0:h]/h-.5)*2; rr=np.hypot(xx,yy); an=np.arctan2(yy,xx); w=.5+.5*np.sin(rr*15-an*2); w=np.clip(w*1.6-.35,0,1)*np.clip(1.3-rr*.6,0,1); w=w*.85+paint.brush_noise(h,h,5,14,4,700)*.3-.1; c=np.clip(hexc(col)*(1-w[...,None])+hexc(hi)*w[...,None],0,1); addg(s,'curl',merge(G),(c*255).astype('u1'),bone='head',ori=False,width=width,ink=ink)
    if cap: hcap(s,col)
def hairline(s,P,back=0.,top=.95):
    k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; R=(P-e)/k; a=-R[:,2]-(.80+back+(.85-R[:,1])*.85); return np.minimum(np.maximum(a,(R[:,1]-top)*2.5),R[:,1]+1.45)*k
def hcap(s,col,f='hair_short04',push=.02,tex=None,back=0.,top=.95):
    P,T,uv,Tu,W,M,h=s.proxy(f,None); P=P+vnorm(P,T)*push; P,T,uv,Tu,W,M=fit.cut(P,T,uv,Tu,W,M,hairline(s,P,back,top)); s.add('cap',P,T,uv,Tu,solid(col) if tex is None else tex,W,M,width=8 if tex is None else 120,ink=.6)
def trim(s,P,T,y=-.05,z=-1.55,y2=.75,z2=-.75):
    """髮帽修掉太前面的鬢角"""
    k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; R=(P[T].mean(1)-e)/k; return ~((R[:,1]<y)&(R[:,2]>z))&~((R[:,1]<y2)&(R[:,2]>z2))
def ringat(s,a,b,t,mar=.03,n=22,only=None,tilt=(0,0,0)):
    """繞著骨段 a→b 的 t 處一圈（貼皮膚外 mar）"""
    A,B=s.J[a+'____head'],s.J[b+'____head']; c=A+(B-A)*t; d=(B-A)/np.linalg.norm(B-A)+np.asarray(tilt); d/=np.linalg.norm(d); u=np.cross(d,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(d,u); V=s.V[:13380]; q=V-c; h=q@d; near=(np.abs(h)<.13)&(np.linalg.norm(q,axis=1)<1.0); q=q[near]; an=np.arctan2(q@v,q@u); r=np.linalg.norm(q-np.outer(q@d,d),axis=1); P=[]
    for i in range(n):
        th=2*np.pi*i/n; w=np.abs((an-th+np.pi)%(2*np.pi)-np.pi)<.5; P.append(c+(np.cos(th)*u+np.sin(th)*v)*((r[w].max() if w.any() else r.max())+mar))
    P=np.array(P); return P,c,d
# ---------- 布料與花樣 ----------
def fabric(col,w=512,h=512,seed=1,amt=.22,hue=None,ang=None):
    """厚塗單色布：大筆觸深淺"""
    g=cv2.resize(paint.brush_noise(w//2,h//2,seed,60,11,1500,ang),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]-.5; c=hexc(col)*(1+g*amt*2); 
    if hue: c=c*(1-np.clip(g*2,0,1)*.5)+hexc(hue)*np.clip(g*2,0,1)*.5
    return np.clip(c,0,1)
def u8(c): return (np.clip(c,0,1)*255+.5).astype('u1')
def stripes(c,col,n=26,wd=.18,vert=True):
    h,w=c.shape[:2]; t=(np.arange(w)/w if vert else np.arange(h)/h)*n%1; m=(t<wd).astype('f4'); m=m[None,:,None] if vert else m[:,None,None]; return c*(1-m)+hexc(col)*m
def plaid(c,cols,n=9):
    h,w=c.shape[:2]; o=c.copy()
    for k,(col,wd,off,al) in enumerate(cols):
        for ax in(0,1): t=(np.arange((w,h)[ax])/(w,h)[ax]*n+off)%1; m=((t<wd)*al).astype('f4'); m=m[None,:,None] if ax==0 else m[:,None,None]; o=o*(1-m)+hexc(col)*m
    return o
def flower(im,x,y,r,col,cen='#f7d34a',pet=5,a=0,dark=None,lay=2):
    h,w=im.shape[:2]
    for L in range(lay):
        rr=r*(1-.38*L); cc=(hexc(col)*(1-.16*L*0)+ (0 if not L else .14)).clip(0,1); dd=hexc(dark) if dark else hexc(col)*.55
        for ox in(-w,0,w):
            for oy in(-h,0,h):
                if not(-r*2<x+ox<w+r*2 and -r*2<y+oy<h+r*2): continue
                for p in range(pet): b=a+L*.6+p*2*np.pi/pet; c=(int(x+ox+np.cos(b)*rr*.55),int(y+oy+np.sin(b)*rr*.55)); cv2.ellipse(im,c,(int(rr*.56),int(rr*.44)),np.degrees(b),0,360,dd.tolist(),-1,cv2.LINE_AA); cv2.ellipse(im,c,(int(rr*.49),int(rr*.37)),np.degrees(b),0,360,cc.tolist(),-1,cv2.LINE_AA)
                cv2.circle(im,(int(x+ox),int(y+oy)),max(2,int(rr*.2)),hexc(cen).tolist(),-1,cv2.LINE_AA)
def leaf(im,x,y,r,col,a):
    h,w=im.shape[:2]
    for ox in(-w,0,w):
        for oy in(-h,0,h): 
            c=(int(x+ox+np.cos(a)*r),int(y+oy+np.sin(a)*r)); cv2.ellipse(im,c,(int(r*.8),int(r*.3)),np.degrees(a),0,360,(hexc(col)*.6).tolist(),-1,cv2.LINE_AA); cv2.ellipse(im,c,(int(r*.72),int(r*.22)),np.degrees(a),0,360,hexc(col).tolist(),-1,cv2.LINE_AA)
def scatter(w,h,n,mind,seed):
    r=np.random.default_rng(seed); P=[]
    for i in range(20000):
        p=r.uniform(0,1,2)*[w,h]
        if all(np.hypot(*(((p-q+[w/2,h/2])%[w,h])-[w/2,h/2]))>mind for q in P): P.append(p)
        if len(P)>=n: break
    return P,r
def hawaii(w=640,h=640,base='#1f8f8a',seed=3):
    im=fabric(base,w,h,seed,.12).astype('f4').copy(); P,r=scatter(w,h,30,92,seed)
    for i,p in enumerate(P):
        a=r.uniform(0,6.28)
        for k in range(3): leaf(im,p[0],p[1],r.uniform(40,54),['#2f6b2e','#5aa03c','#124f3d'][k],a+k*2.1)
        flower(im,p[0],p[1],r.uniform(30,40),['#ff5a3c','#ffd23f','#ff8fb0','#fff1dc'][i%4],'#ffcf3a' if i%4!=1 else '#d8432b',5,a)
    return im
def hakka(w=640,h=640,base='#b3142c',seed=7):
    """客家花布：大牡丹"""
    im=fabric(base,w,h,seed,.10).astype('f4').copy(); P,r=scatter(w,h,20,120,seed)
    for i,p in enumerate(P):
        a=r.uniform(0,6.28)
        for k in range(4): leaf(im,p[0],p[1],r.uniform(56,72),['#2f7d4a','#8bbf5a','#1c5a5e','#d8c04a'][k%4],a+k*1.6)
        flower(im,p[0],p[1],r.uniform(52,64),['#ff9db8','#fff0e2','#f7b23c','#e76a9b'][i%4],'#f7d34a',8,a,lay=3)
    Q,r=scatter(w,h,60,60,seed+1)
    for q in Q: flower(im,q[0],q[1],11,['#ffe7a8','#9fd6ff','#ffc0d0'][int(r.integers(3))],'#d8432b',5,r.uniform(0,6),lay=1)
    return im
def dragon(w=768,h=768,base='#14110f',seed=5):
    """黑底金紋（雲龍鱗片）"""
    im=fabric(base,w,h,seed,.25,'#3a2a18').astype('f4').copy(); r=np.random.default_rng(seed); g='#e8b23a'
    for k in range(5):
        t=np.linspace(0,1,90); x0,y0=r.uniform(0,w),r.uniform(0,h); a0=r.uniform(0,6.28); X=[];x,y=x0,y0
        for q in t: a=a0+1.9*np.sin(q*9+k)+q*3; x+=np.cos(a)*8.5; y+=np.sin(a)*8.5; X.append((x,y))
        for i,(x,y) in enumerate(X):
            R=int(23*(1-abs(i/89-.35)*1.1))
            if R<4: continue
            for ox in(-w,0,w):
                for oy in(-h,0,h): 
                    c=(int(x+ox),int(y+oy)); cv2.circle(im,c,R,hexc('#7a4a12').tolist(),-1,cv2.LINE_AA); cv2.circle(im,c,max(2,R-4),hexc(g if i%3 else '#f7d873').tolist(),-1,cv2.LINE_AA); cv2.circle(im,(c[0]+3,c[1]+3),max(1,R-9),hexc('#a8661c').tolist(),-1,cv2.LINE_AA)
    P,_=scatter(w,h,20,130,seed)
    for i,p in enumerate(P):
        sg=1 if i%2 else -1
        for ox in(-w,0,w):
            for oy in(-h,0,h):
                if not(-70<p[0]+ox<w+70 and -70<p[1]+oy<h+70): continue
                for (dx,R,tn) in((0,24,2.1),(sg*34,17,1.8),(-sg*30,14,1.7)):
                    t=np.linspace(0,tn*2*np.pi,60); rr=R*(1-t/t[-1]*.92); q=np.stack([p[0]+ox+dx+sg*rr*np.cos(t),p[1]+oy+rr*np.sin(t)*.82-abs(dx)*.12],1); cv2.polylines(im,[np.round(q*8).astype(np.int32)],False,hexc('#e0a63a').tolist(),4,cv2.LINE_AA,3)
                q=np.stack([p[0]+ox+np.linspace(-52,52,30),p[1]+oy+20+6*np.sin(np.linspace(0,9,30))],1); cv2.polylines(im,[np.round(q*8).astype(np.int32)],False,hexc('#a8701f').tolist(),4,cv2.LINE_AA,3)
    return im
def knit(col,w=512,h=512,n=46):
    y,x=np.mgrid[0:h,0:w]; u=x/w*n; v=y/h*n*1.15; f=u%1; k=np.abs(f-.5)*2; s=.5+.5*np.sin((v+k*.55)*2*np.pi); g=.72+.34*s*(.35+.65*np.sin(np.pi*np.clip(f*2%1,0,1))); return np.clip(hexc(col)*g[...,None]*fabric('#ffffff',w,h,3,.1),0,1)
# ---------- 衣服工具 ----------
def comps(T,n):
    p=np.arange(n)
    def f(i):
        while p[i]!=i: p[i]=p[p[i]]; i=p[i]
        return i
    for a,b,c in T: x,y,z=f(a),f(b),f(c); p[y]=x; p[f(z)]=x
    r=np.array([f(i) for i in range(n)]); return r
def wear(s,f,tex,ymin=-.9,push=0,sel=None,name=None,width=700,tile=None,arm=0,cuff=0,**k):
    """穿衣：腰下剪掉；sel(P中心, uv中心)→保留的面"""
    P,T,uv,Tu,W,M,hide=s.proxy(f,None,push=push); P,T,uv,Tu,W,M=fit.cut(P,T,uv,Tu,W,M,P[:,1]-ymin); c=P[T].mean(1); u=uv[Tu].mean(1); ok=np.ones(len(T),bool)
    if sel is not None: ok&=sel(c,u)
    if tile: uv=uv*tile; t=tex; n=int(np.ceil(max(tile if np.ndim(tile) else (tile,tile)))); uv=uv/n; tex=np.tile(cv2.resize(t,(max(64,1024//n),)*2,interpolation=cv2.INTER_AREA),(n,n,1))
    s.add(name or f,P,T[ok],uv,Tu[ok],tex,W,M,width=width,**k); fit.dress(s,arm=arm,cuff=cuff); q=s.parts[-1]; return q['P'],q['T'],uv,q['Tu'],q['W'],M,hide
def front(s,x,y,off=.06,mesh=None):
    """胸前表面的點：從前面往後找最靠前的"""
    V,N=mesh if mesh else (s.V[:13380],s.N[:13380]); d=(V[:,0]-x)**2+(V[:,1]-y)**2; j=np.argsort(d)[:24]; j=j[V[j,2]>V[j,2].max()-.5]; w=1/(d[j]+1e-3); w/=w.sum(); n=(N[j]*w[:,None]).sum(0); n/=np.linalg.norm(n)+1e-9; return np.array([x,y,(V[j,2]*w).sum()])+n*off,n
def strip(s,name,pts,wid,tex,off=.07,mesh=None,th=.35,bone=None,**k):
    """貼著胸口的帶子（領帶、掛繩…）pts=[(x,y,寬)]"""
    Q=[];N=[];R=[]
    for x,y,w in pts: a,b=front(s,x,y,off,mesh); Q.append(a);N.append(b);R.append(w*wid)
    g=tube(np.array(Q),np.array(R),8,th,np.array(N)); addg(s,name,g,tex,bone=bone,cl=0 if bone else 1,**k); return np.array(Q)
def hood(s,tex,r=.32,**k):
    """帽T的帽子堆在脖子後面"""
    c=s.J['neck01____head']; P=[];R=[]
    for i in range(28): a=np.pi+np.pi*2*i/28; b=np.cos(a); P.append([c[0]+np.sin(a)*(1.04),c[1]+.12-(.42 if b>0 else .0)*b+(.02*(-b) if b<0 else 0),c[2]+b*(.86 if b>0 else .98)-.02]); R.append(r*(.66+.42*max(0,-b)))
    fit.tuck(s,P,R); p=np.array(P+P[:1]); addg(s,'hood',tube(p,np.array(R+R[:1]),10,cap=False),tex,cl=1,**k)
def apron(s,mesh,tex,y0,y1,x1,off=.05,name='apron',width=300,bib=1.,**k):
    """圍裙：在衣服前面鋪一張格子布，邊緣平整"""
    P,T,uv,Tu,W,M=mesh; N=vnorm(P,T); used=np.unique(T); P,N=P[used],N[used]; f=N[:,2]>-.1; P,N=P[f],N[f]; nx,ny=26,30; Z=np.zeros((ny,nx)); X=np.zeros((ny,nx)); Y=np.zeros((ny,nx)); tr=cKDTree(P[:,:2])
    for j in range(ny):
        v=j/(ny-1); y=y1+(y0-y1)*v; b=np.clip((v-.24)/.14,0,1); b=b*b*(3-2*b); w=x1*(bib+(1-bib)*b)
        for i in range(nx):
            x=(i/(nx-1)-.5)*2*w; d,q=tr.query([x,y],24); z=P[q,2]; g=z>z.max()-.35; X[j,i],Y[j,i],Z[j,i]=x,y,(z[g]/(d[g]+.02)).sum()/(1/(d[g]+.02)).sum()
    Z0=Z.astype('f4'); D9=cv2.dilate(Z0,np.ones((5,5),np.uint8)); Z=np.maximum(cv2.GaussianBlur(D9,(0,0),1.8),D9-.05)+off; G=np.stack([X,Y,Z],-1).reshape(-1,3); T2=[]
    for j in range(ny-1):
        for i in range(nx-1): a=j*nx+i; T2+=[(a,a+nx,a+1),(a+1,a+nx,a+nx+1)]
    U=np.stack(np.meshgrid(np.arange(nx)/(nx-1),np.arange(ny)/(ny-1)),-1).reshape(-1,2); r=s.a['regions']; addg(s,name,(G,np.array(T2),U),tex,ori=False,width=width,cl=1,**k)
def sleeve(s,tex,a=.12,b=.98,off=.07,name='cuff',width=220,puff=.05,**k):
    """袖套：前臂外面套一圈"""
    for sd in('.L','.R'):
        A,B=s.J['lowerarm01'+sd+'____head'],s.J['wrist'+sd+'____head']; r=s.a['regions']; V=s.V; ax=(B-A)/np.linalg.norm(B-A); L=np.linalg.norm(B-A); q=V[:13380]-A; h=q@ax; near=(r[:13380]>=4)&(r[:13380]<=5)&(np.sign(V[:13380,0])==np.sign(A[0]))&(h>-.1*L)&(h<1.02*L); u=np.cross(ax,[0,0,1]); u/=np.linalg.norm(u); v=np.cross(ax,u); q=q[near]; hh=h[near]; an=np.arctan2(q@v,q@u); rr=np.linalg.norm(q-np.outer(q@ax,ax),axis=1); P=[];UV=[]; m,n=12,16
        for i in range(m+1):
            t=a+(b-a)*i/m; 
            for j in range(n):
                th=2*np.pi*j/n; w=(np.abs((an-th+np.pi)%(2*np.pi)-np.pi)<.6)&(np.abs(hh-t*L)<.22); R=(rr[w].max() if w.any() else rr[np.abs(hh-t*L)<.4].mean())+off+puff*np.sin(np.pi*i/m)*(1 if i%2 else .75); 
                if i in(0,m): R-=off*.7
                P.append(A+ax*t*L+(np.cos(th)*u+np.sin(th)*v)*R); UV.append((j/n,i/m))
        P=np.array(P); T=[]
        for i in range(m):
            for j in range(n): p=i*n+j;q2=i*n+(j+1)%n; T+=[(p,q2,p+n),(q2,q2+n,p+n)]
        addg(s,name+sd,(P,orient(P-P.mean(0),np.array(T)),np.array(UV)),tex,ori=False,width=width,only=(r==5)|(r==4),**k)
def rim(c,rx,ry,r,nor=(0,0,1),n=26,seg=6,pw=2.):
    a=np.arange(n+1)/n*2*np.pi; sg=lambda v:np.sign(v)*np.abs(v)**(2/pw); p=np.stack([c[0]+rx*sg(np.cos(a)),c[1]+ry*sg(np.sin(a)),np.full(n+1,c[2])],1); return tube(p,r,seg,cap=False)
def glasses(s,rx=.36,ry=.34,r=.028,col=None,pw=2.,dz=.30,dy=0.,lens=None,temple=True,prop=None,gap=0,ink=.5):
    e,f=s.J['eye.L____head'],s.J['eye.R____head']; k=(e[0]-f[0])/.62; G=[];L=[]; zf=max(skinpt(s,0,-.1)[0][2],0); z=e[2]+dz*k
    for c in(e,f): sx=np.sign(c[0]); cc=np.array([c[0]+sx*gap*k,c[1]+dy*k,z]); G.append(rim(cc,rx*k,ry*k,r*k,pw=pw))
    a=np.linspace(-1,1,7); x=(e[0]+gap*k-rx*k*.96); G.append(tube(np.stack([a*x,e[1]+dy*k+.10*k*(1-a*a)+ry*k*.2,z+.05*k*(1-a*a)],1),r*k*.95,6))
    if temple:
        rimQ=np.vstack([g[0] for g in G]); fit.dropnear(s,'curl',rimQ,.05*k)
        for g in fit.temples(s,[[sx*(e[0]+gap*k+rx*k*.96),e[1]+dy*k+ry*k*.30,z] for sx in(1,-1)],r*k*.9,k): G.append(g)
    if lens:
        for c in(e,f):
            sx=np.sign(c[0]); cc=np.array([c[0]+sx*gap*k,c[1]+dy*k,z]); n=22; a=np.arange(n)/n*2*np.pi; sg=lambda v:np.sign(v)*np.abs(v)**(2/pw); p=np.vstack([[cc+[0,0,.05*k]],np.stack([cc[0]+rx*k*sg(np.cos(a)),cc[1]+ry*k*sg(np.sin(a)),np.full(n,cc[2])],1)]); t=np.array([(0,1+i,1+(i+1)%n) for i in range(n)]); u=np.vstack([[.5,.5],np.stack([.5+.5*np.cos(a),.5-.5*np.sin(a)],1)]); L.append((p,t,u))
    return G,L

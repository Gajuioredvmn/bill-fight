# 場景搭建：盒子、圓柱、車削、布條、看板字 → 烘燈光與遮蔽 → 一個檔
import sys,os; sys.path.insert(0,'/home/claude/w/art')
import numpy as np, cv2, json, struct, time, paint
from PIL import Image,ImageDraw,ImageFont
from build import hexc,vnorm,OUT
from kit import fabric,u8,stripes,plaid,tube,sphere,orient,merge
FD='/home/claude/w/fonts/'; FT=dict(reg='ReggaeOne-Regular.ttf',pot='PottaOne-Regular.ttf',dela='DelaGothicOne-Regular.ttf',kai='LXGWWenKaiTC-Bold.ttf',hun='Huninn-Regular.ttf',lub='WDXLLubrifontTC-Regular.ttf',yuji='YujiBoku-Regular.ttf',ser='CactusClassicalSerif-Regular.ttf',ram='RampartOne-Regular.ttf')
_f={}
def font(n,s): return _f.setdefault((n,s),ImageFont.truetype(FD+FT[n],s))
_cm={}
def has(n,ch):
    if n not in _cm:
        from fontTools.ttLib import TTFont; _cm[n]=set(TTFont(FD+FT[n],lazy=True).getBestCmap())
    return ord(ch) in _cm[n]
def pickf(n,t):
    for k in(n,'pot','dela','kai'):
        if all(has(k,c) for c in t if c.strip()): return k
    return 'kai'
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in(0,2,4))
def canvas(w,h,col,amt=.16,seed=1,hue=None): return Image.fromarray(u8(fabric(col,w,h,seed,amt,hue))[...,::-1].copy())
def arr(im): return np.array(im.convert('RGB'))[...,::-1].copy()
def text(D,xy,t,f,s,fill,stroke=0,sf=None,anchor='mm',vert=False,gap=1.02):
    ft=font(pickf(f,t),s)
    if vert:
        x,y=xy; n=len(t); y0=y-(n-1)*s*gap/2
        for i,ch in enumerate(t): D.text((x,y0+i*s*gap),ch,font=ft,fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=sf)
    else: D.text(xy,t,font=ft,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sf)
def oil(im,R=3,q=70): return paint.kuwahara(im if isinstance(im,np.ndarray) else arr(im),R,q,1.8)
def tiles(w,h,nx,ny,c1,c2=None,grout='#d8d0bc',seed=1,jit=.12,checker=False):
    r=np.random.default_rng(seed); im=np.zeros((h,w,3),'f4')+hexc(grout); 
    for j in range(ny):
        for i in range(nx):
            x0,x1=int(i*w/nx)+1,int((i+1)*w/nx)-1; y0,y1=int(j*h/ny)+1,int((j+1)*h/ny)-1; c=hexc(c2 if (c2 and ((i+j)%2 if checker else r.random()<.3)) else c1)*(1+r.normal(0,jit)); im[y0:y1,x0:x1]=c; im[y0:y0+max(1,(y1-y0)//6),x0:x1]*=1.18
    return oil(u8(im),2)
def planks(w,h,n,col,seed=1,vert=True,amt=.2):
    r=np.random.default_rng(seed); g=fabric(col,w,h,seed,amt,None,1.57 if vert else 0)
    for i in range(n):
        a,b=int(i*(w if vert else h)/n),int((i+1)*(w if vert else h)/n); k=1+r.normal(0,.09)
        if vert: g[:,a:b]*=k; g[:,a:a+2]*=.55
        else: g[a:b]*=k; g[a:a+2]*=.55
    return u8(g)
class Set:
    def __init__(s,name): s.name=name; s.G=[]; s.L=[]; s.amb=np.array([.34,.28,.36]); s.subs={}
    def add(s,g,tex,ink=1.,gloss=0.,glow=0.,w=None,ori=False,R=None,at=None,lit=1.,noao=False):
        P,T,U=g; P=np.asarray(P,'f8').copy(); T=np.asarray(T); 
        if ori: T=orient(P-P.mean(0),T)
        if R is not None: a,b,c=[np.radians(x) for x in R]; ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c); M=np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])@np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]])@np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]]); P=P@M.T
        if at is not None: P=P+np.asarray(at)
        if isinstance(tex,str): tex=np.full((8,8,3),(hexc(tex)*255).astype('u1'),'u1')
        s.G.append(dict(P=P,T=T,U=np.asarray(U,'f8'),tex=tex if isinstance(tex,np.ndarray) else arr(tex),ink=ink,gloss=gloss,glow=glow,w=w or 0,lit=lit,noao=noao)); return s
    def light(s,p,col,k=1.,r=1.5,shadow=True): s.L.append((np.array(p,'f8'),hexc(col)[::-1]*k,r,shadow)); return s
    def quad(s,c,u,v,tex,nu=None,nv=None,**k):
        """中心 c，半邊向量 u（右）v（上）"""
        c,u,v=[np.array(x,'f8') for x in(c,u,v)]; nu=nu or max(1,int(np.linalg.norm(u)*2/.28)); nv=nv or max(1,int(np.linalg.norm(v)*2/.28)); nu,nv=min(nu,26),min(nv,22); a,b=np.meshgrid(np.linspace(-1,1,nu+1),np.linspace(1,-1,nv+1)); P=c+a[...,None]*u+b[...,None]*v; U=np.stack([(a+1)/2,(1-b)/2],-1); T=[]
        for j in range(nv):
            for i in range(nu): p=j*(nu+1)+i; T+=[(p,p+nu+1,p+1),(p+1,p+nu+1,p+nu+2)]
        return s.add((P.reshape(-1,3),np.array(T),U.reshape(-1,2)),tex,**k)
    def box(s,c,sz,tex,front=None,sub=.35,R=None,ink=1.,top=None,**k):
        x,y,z=[v/2 for v in sz]; F=[((0,0,z),(x,0,0),(0,y,0),front),((0,0,-z),(-x,0,0),(0,y,0),None),((x,0,0),(0,0,-z),(0,y,0),None),((-x,0,0),(0,0,z),(0,y,0),None),((0,y,0),(x,0,0),(0,0,-z),top),((0,-y,0),(x,0,0),(0,0,z),None)]; Ps=[];Ts=[];Us=[];o=0
        for (q,u,v,t) in F:
            q,u,v=[np.array(a,'f8') for a in(q,u,v)]; nu=max(1,min(14,int(np.linalg.norm(u)*2/sub))); nv=max(1,min(14,int(np.linalg.norm(v)*2/sub))); a,b=np.meshgrid(np.linspace(-1,1,nu+1),np.linspace(1,-1,nv+1)); P=(q+a[...,None]*u+b[...,None]*v).reshape(-1,3); U=np.stack([(a+1)/2,(1-b)/2],-1).reshape(-1,2); T=[]
            for j in range(nv):
                for i in range(nu): p=j*(nu+1)+i; T+=[(p,p+nu+1,p+1),(p+1,p+nu+1,p+nu+2)]
            if t is not None: s.add((P,np.array(T),U),t,R=R,at=c,ink=ink,**k)
            else: Ps.append(P);Ts.append(np.array(T)+o);Us.append(U);o+=len(P)
        if Ps: s.add((np.concatenate(Ps),np.concatenate(Ts),np.concatenate(Us)),tex,R=R,at=c,ink=ink,**k)
        return s
    def cyl(s,a,b,r0,r1,tex,n=14,**k):
        a,b=np.array(a,'f8'),np.array(b,'f8'); g=tube(np.array([a,a+(b-a)*.5,b]),np.array([r0,(r0+r1)/2,r1]),n); P,T,U=g; return s.add((P,orient(P-P.mean(0),T),U),tex,**k)
    def lathe(s,c,pr,tex,n=20,**k):
        """pr=[(半徑,高)] 由下往上"""
        pr=np.array(pr,'f8'); m=len(pr); a=np.arange(n+1)/n*2*np.pi; P=np.stack([np.outer(pr[:,0],np.sin(a)),np.repeat(pr[:,1:2],n+1,1),np.outer(pr[:,0],np.cos(a))],-1); U=np.stack(np.meshgrid(a/(2*np.pi),1-np.arange(m)/(m-1)),-1); T=[]
        for j in range(m-1):
            for i in range(n): p=j*(n+1)+i; T+=[(p,p+1,p+n+1),(p+1,p+n+2,p+n+1)]
        return s.add((P.reshape(-1,3),np.array(T),U.reshape(-1,2)),tex,at=c,**k)
    def ball(s,c,r,tex,sq=(1,1,1),nu=14,nv=9,**k): P,T,U=sphere(c,r,nu,nv,sq); return s.add((P,orient(P-P.mean(0),T),U),tex,**k)
    def wire(s,pts,r,tex,seg=5,**k): P,T,U=tube(np.array(pts,'f8'),r,seg); return s.add((P,orient(P-P.mean(0),T) if len(pts)<4 else T,U),tex,**k)
    def group(s,name): s.subs[name]=len(s.G); return s
    # ---- 常用物件 ----
    def lantern(s,c,r=.13,txt=None,col='#d8261f',glow=.75,cord=.5):
        im=canvas(256,128,col,.12,3); D=ImageDraw.Draw(im)
        for i in range(12): D.line((i*256/12,0,i*256/12,128),fill=rgb('#8f1212'),width=3)
        if txt: text(D,(64,64),txt,'reg',74 if len(txt)==1 else 44,rgb('#ffd34d')); text(D,(192,64),txt,'reg',74 if len(txt)==1 else 44,rgb('#ffd34d'))
        s.ball(c,r,arr(im),(1,.86,1),16,10,glow=glow,noao=True); x,y,z=c; s.cyl((x,y+r*.80,z),(x,y+r*.98,z),r*.42,r*.42,'#d9a226',10); s.cyl((x,y-r*.98,z),(x,y-r*.80,z),r*.42,r*.42,'#d9a226',10); s.wire([(x,y+r*.95,z),(x,y+r*.95+cord,z)],.006,'#2a1512',4,ink=.4)
        for k in range(3): s.wire([(x+(k-1)*.018,y-r*.98,z),(x+(k-1)*.03,y-r*1.75,z)],.008,'#e8b02c',4,ink=.3)
        return s
    def stool(s,c,col='#d8332c',h=.46):
        x,y,z=c; s.lathe((x,y,z),[(.10,h),(.155,h-.005),(.165,h-.03),(.165,h-.07)],col,14); 
        for k in range(4): a=k*np.pi/2+.78; s.cyl((x+np.cos(a)*.13,y+h-.05,z+np.sin(a)*.13),(x+np.cos(a)*.19,y,z+np.sin(a)*.19),.022,.026,col,6)
        return s
    def disc(s,c,r,tex,n=40,m=7,**k):
        P=[(0,0,0)];U=[(.5,.5)];T=[]
        for j in range(1,m+1):
            for i in range(n): a=2*np.pi*i/n; q=j/m; P.append((np.sin(a)*q*r,0,np.cos(a)*q*r)); U.append((.5+.5*q*np.sin(a),.5+.5*q*np.cos(a)))
        for i in range(n): T.append((0,1+i,1+(i+1)%n))
        for j in range(m-1):
            for i in range(n): a=1+j*n+i;b=1+j*n+(i+1)%n; T+=[(a,a+n,b),(b,a+n,b+n)]
        return s.add((np.array(P,'f8'),np.array(T),np.array(U)),tex,at=c,**k)
    def table(s,c,r=.55,h=.72,cloth='#c8242a',top=None,skirt=.22,seg=26,leg=True):
        x,y,z=c; t=u8(fabric(cloth,256,256,2,.14)) if isinstance(cloth,str) else cloth; s.lathe((x,y+h,z),[(r*1.0,-skirt),(r*1.02,-skirt*.5),(r,-.012),(r*.985,0)],t[:max(8,t.shape[0]//5)],seg); s.disc((x,y+h,z),r*.985,t,seg,8 if r>.5 else 3,ink=0)
        if leg: s.cyl((x,y,z),(x,y+h-.05,z),.05,.05,'#4a3a36',8); s.lathe((x,y,z),[(.26,0),(.24,.03),(.05,.06)],'#4a3a36',12)
        return s
    def bottle(s,c,col='#2f7a3c',lab='#f2e2b8',h=.27,r=.034,cap='#d9b13a',txt=None):
        x,y,z=c; s.lathe((x,y,z),[(r*.9,0),(r,.012),(r,h*.52),(r*.92,h*.60),(r*.42,h*.74),(r*.38,h*.96),(r*.44,h*.97),(r*.44,h)],col,12,gloss=.7,ink=.7); im=canvas(96,48,lab,.08); D=ImageDraw.Draw(im); text(D,(24,24),txt or '好客','reg',26,rgb('#b3202c')); text(D,(72,24),txt or '好客','reg',26,rgb('#b3202c')); s.lathe((x,y,z),[(r*1.03,h*.16),(r*1.03,h*.46)],np.roll(arr(im),24,1),12,ink=0,w=60); s.lathe((x,y,z),[(r*.46,h*.96),(r*.46,h*1.0),(.001,h*1.005)],cap,10,ink=.5); return s
    def plate(s,c,r=.11,col='#f7f1e4',rim='#2f6f9a',h=.018):
        im=np.zeros((64,8,3),'f4')+hexc(col); im[int(64*.30):int(64*.42)]=hexc(rim); return s.lathe(c,[(r*.45,0),(r*.55,.003),(r*.92,h*.75),(r,h),(r*.97,h*1.05),(r*.6,h*.35),(.001,h*.28)],u8(im),22,gloss=.35,ink=.7,w=12)
    def bowl(s,c,r=.06,col='#f7f1e4',rim='#c8322c',h=.05): im=np.zeros((64,8,3),'f4')+hexc(col); im[int(64*.36):int(64*.46)]=hexc(rim); return s.lathe(c,[(r*.45,0),(r*.5,h*.12),(r*.85,h*.55),(r,h),(r*.95,h),(r*.78,h*.55),(.001,h*.22)],u8(im),18,gloss=.35,ink=.7,w=12)
    def glass(s,c,r=.028,h=.075,fill='#e8b23a',lv=.8,foam=True):
        x,y,z=c; s.lathe((x,y,z),[(r*.8,0),(r*.86,h*lv),(.001,h*lv)],fill,12,ink=.3,glow=.12); 
        if foam: s.lathe((x,y,z),[(r*.87,h*lv),(r*.9,h*lv*1.12),(.001,h*lv*1.16)],'#fff6e0',12,ink=.3)
        s.lathe((x,y,z),[(r*.95,h*.96),(r,h),(r*.93,h*.985)],'#cfe6ea',12,ink=.4,gloss=.6); return s
    # ---- 完成 ----
    def finish(s,size=2048,rays=30,q=84,name=None,offset=None):
        import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
        t0=time.time(); name=name or s.name; VP=[];VN=[];VU=[];VC=[];VT=[];crops=[];off=0;rng=[]; 
        for i,g in enumerate(s.G):
            P,T,U,t=g['P'],g['T'],g['U'],g['tex']; n=vnorm(P,T); lo,hi=P.min(0),P.max(0); ext=np.linalg.norm(hi-lo); tw=g['w'] or t.shape[1]; flat=t.reshape(-1,3).std(0).max()<1.5; c=t[:2,:2] if flat else t
            if not flat and tw!=t.shape[1]: c=cv2.resize(t,(int(tw),max(2,int(t.shape[0]*tw/t.shape[1]))),interpolation=cv2.INTER_AREA)
            crops.append(c); VP.append(P);VN.append(n);VU.append(U); C=np.zeros((len(P),4)); C[:,0]=1; C[:,1]=g['ink']; C[:,2]=g['gloss']; C[:,3]=g['glow']; VC.append(C); VT.append(T+off); rng.append((off,off+len(P),i)); off+=len(P)
        P=np.concatenate(VP);N=np.concatenate(VN);U=np.concatenate(VU);C=np.concatenate(VC);T=np.concatenate(VT)
        # 圖集
        uniq={}; key=[]
        for c in crops: k=(c.shape,c.tobytes()); key.append(uniq.setdefault(k,len(uniq)))
        ims=[None]*len(uniq)
        for c,k in zip(crops,key): ims[k]=c
        order=sorted(range(len(ims)),key=lambda i:-ims[i].shape[0]); k=1.
        while True:
            x=y=2;h=0;ok=True;pos={}
            for i in order:
                ih,iw=[max(2,int(v*k)) if v>4 else v for v in ims[i].shape[:2]]
                if x+iw+4>size: x=2;y+=h+4;h=0
                if y+ih+4>size or iw+4>size: ok=False;break
                pos[i]=(x,y,iw,ih);x+=iw+4;h=max(h,ih)
            if ok: break
            k*=.95
        A=np.zeros((min(size,y+h+4 if y+h+4>size//2 else size//2),size,3),'u1'); H=A.shape[0]
        for i,im in enumerate(ims): x,y,iw,ih=pos[i]; q2=cv2.resize(im,(iw,ih),interpolation=cv2.INTER_AREA); A[y-2:y+ih+2,x-2:x+iw+2]=cv2.copyMakeBorder(q2,2,2,2,2,cv2.BORDER_REPLICATE)
        for (a,b,i) in rng: x,y,iw,ih=pos[key[i]]; u=np.clip(U[a:b],0,1); U[a:b]=np.stack([(x+.5+u[:,0]*(iw-1))/size,(y+.5+u[:,1]*(ih-1))/H],1)
        # 燈光＋遮蔽
        bv=BVHTree.FromPolygons([tuple(p) for p in P],[tuple(int(v) for v in t) for t in T]); kk=np.arange(rays)+.5; ph=np.arccos(1-kk/rays*.96); th=np.pi*(1+5**.5)*kk; d=np.stack([np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)],1); L=np.zeros((len(P),3)); skip=np.zeros(len(P),bool); 
        for (a,b,i) in rng: skip[a:b]=s.G[i]['noao']
        glow=C[:,3]; 
        for i in range(len(P)):
            p,n=P[i],N[i]; q0=Vector(p+n*.012)
            if not skip[i]:
                t=np.cross(n,[0,1,0] if abs(n[1])<.9 else [1,0,0]); t/=np.linalg.norm(t)+1e-9; bt=np.cross(n,t); D=d[:,0:1]*t+d[:,1:2]*bt+d[:,2:3]*n; h=0
                for j in range(rays):
                    z=bv.ray_cast(q0,Vector(D[j]),.9)
                    if z[0] is not None: h+=(1-z[3]/.9)
                C[i,0]=np.clip(1-h/rays*1.15,0,1)
            l=s.amb.copy()
            for (lp,lc,lr,sh) in s.L:
                v=lp-p; dd=np.linalg.norm(v); v/=dd+1e-9; nl=max(0,(v@n)*.8+.2); at=1/(1+(dd/lr)**2)
                if nl*at<.01: continue
                if sh:
                    z=bv.ray_cast(q0,Vector(v),max(.01,dd-.22))
                    if z[0] is not None: nl*=.22
                l+=lc*nl*at
            L[i]=l
        lo,hi=P.min(0),P.max(0); B=bytearray(); Hd=dict(n=len(P),t=len(T),lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),at={},set=1,ah=H/size); 
        def put(k,a):
            while len(B)%4:B.append(0)
            Hd['at'][k]=[len(B),int(a.size)]; B.extend(a.tobytes())
        put('p',((P-lo)/(hi-lo+1e-9)*65535+.5).astype('<u2')); put('n',np.hstack([np.round(N*127),np.zeros((len(N),1))]).astype('i1')); put('u',np.round(np.clip(U,0,1)*65535).astype('<u2')); put('c',np.clip(np.round(C*255),0,255).astype('u1')); put('l',np.hstack([np.clip(np.round(L/2.4*255),0,255),np.zeros((len(L),1))]).astype('u1')); put('i',T.astype('<u2' if len(P)<65536 else '<u4'))
        if s.subs:
            g=[(k,v) for k,v in s.subs.items()]+[(None,len(s.G))]; tc=np.cumsum([0]+[len(x['T']) for x in s.G]); Hd['subs']={g[i][0]:[int(tc[g[i][1]]*3),int((tc[g[i+1][1]]-tc[g[i][1]])*3)] for i in range(len(g)-1)}; Hd['main']=[0,int(tc[g[0][1]]*3)]
        h=json.dumps(Hd,separators=(',',':')).encode(); h+=b' '*((4-len(h)%4)%4); open(OUT+name+'.bin','wb').write(b'CHR1'+struct.pack('<I',len(h))+h+bytes(B)); cv2.imwrite(OUT+name+'.webp',A,[cv2.IMWRITE_WEBP_QUALITY,q]); print(name,'頂點',len(P),'面',len(T),'圖集',A.shape[:2],'縮放 %.2f'%k,os.path.getsize(OUT+name+'.bin')//1000,'KB',os.path.getsize(OUT+name+'.webp')//1000,'KB','%.0f 秒'%(time.time()-t0),flush=True)

# 角色產生器：設定 → 誇張化人體＋衣服＋頭髮＋配件 → 骨架、表情、遮蔽、厚塗貼圖 → 二進位
import sys,os,json,struct,time; sys.path.insert(0,'/home/claude/w/art')
import numpy as np, cv2, mh, paint
from scipy.spatial import cKDTree
TX=mh.A+'textures/'; OUT='/home/claude/w/dist/a/'; os.makedirs(OUT,exist_ok=True)
S=.1  # 1 單位=10 公分 → 公尺
FING=[f'finger{f}-{k}' for f in range(1,6) for k in range(1,4)]
KEEP=['root','spine05','spine03','spine01','neck01','head','eye.L','eye.R']+[b+s for s in('.L','.R') for b in['clavicle','upperarm01','upperarm02','lowerarm01','lowerarm02','wrist']+FING]
LEGS=[b+s for s in('.L','.R') for b in['upperleg01','lowerleg01','foot']]
# 表情：每個由幾個表情單元組成
UNITS={
'blinkL':{'eye-left-closure':1},'blinkR':{'eye-right-closure':1},
'wide':{'eye-left-opened-up':1.1,'eye-right-opened-up':1.1},
'squint':{'eye-left-slit':1,'eye-right-slit':1},
'browUp':{'eyebrows-left-up':1.2,'eyebrows-right-up':1.2,'eyebrows-left-inner-up':.4,'eyebrows-right-inner-up':.4},
'browDown':{'eyebrows-left-down':1.2,'eyebrows-right-down':1.2,'nose-compression':.6},
'browSad':{'eyebrows-left-inner-up':1.3,'eyebrows-right-inner-up':1.3},
'browL':{'eyebrows-left-up':1.3,'eyebrows-left-extern-up':.7},
'smile':{'mouth-corner-puller':1.0,'mouth-retraction':.35},
'frown':{'mouth-depression':1.1},
'open':{'mouth-open':1},
'teeth':{'mouth-part-later':.8,'mouth-upward-retraction':.7,'mouth-depression-retraction':.5},
'oo':{'mouth-pursing':.9,'mouth-protusion':.5},
'sneer':{'nose-left-elevation':1,'nose-right-elevation':1,'nose-compression':.5},
'press':{'mouth-compression':1},
}
MORPH=list(UNITS)+['puff']
def tri4(q): return np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
def tris(fs,fv,fu):
    c=np.concatenate([[0],np.cumsum(np.asarray(fs,int))]).astype(int); T=[];U=[]
    for i,n in enumerate(np.asarray(fs,int)):
        q=c[i]
        for k in range(1,n-1): T.append((fv[q],fv[q+k],fv[q+k+1])); U.append((fu[q],fu[q+k],fu[q+k+1]))
    return np.array(T,int),np.array(U,int)
def vnorm(P,T):
    n=np.zeros_like(P); f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3): np.add.at(n,T[:,k],f)
    return n/np.maximum(1e-9,np.linalg.norm(n,axis=1,keepdims=True))
def imread(f,a=False):
    from PIL import Image
    im=np.array(Image.open(f if f[0]=='/' else TX+f).convert('RGBA' if a else 'RGB')); return im[...,[2,1,0,3]] if a else im[...,::-1].copy()
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(4,2,0)],'f4')/255  # BGR
class Char:
    def __init__(s,cfg):
        s.c=cfg; m,a=mh.base(); s.m=m; s.a=a; V=a['positions'].reshape(-1,3).astype('f8').copy()
        mh.apply(V,mh.macro(cfg.get('g',0),cfg.get('age',35),cfg.get('mus',.5),cfg.get('wt',.5),cfg.get('asian',1),cfg.get('prop',.5),cfg.get('height',.5)))
        mh.apply(V,mh.expand({**{f'eyes/lr-eye-height{i}':cfg.get('eyeopen',.8) for i in(1,2,3)},**cfg.get('d',{})}))
        B=m['bones']; s.par={b['name']:b['parent'] for b in B}; s.bn=[b['name'] for b in B]
        # 骨頭權重（原始）
        n=len(V); wo,wb,wv=a['wOff'],a['wBone'],a['wVal']; s.keep=KEEP+(LEGS if cfg.get('legs') else []); s.kid={k:i for i,k in enumerate(s.keep)}
        def up(b):
            while b not in s.kid: b=s.par[b]
            return s.kid[b]
        mp=np.array([up(b) for b in s.bn]); W=np.zeros((n,len(s.keep)),'f4'); vi=np.repeat(np.arange(n),np.diff(wo.astype(int))); np.add.at(W,(vi,mp[wb]),wv); z=W.sum(1); W[z<1e-6,0]=1; W/=W.sum(1,keepdims=True); s.W=W
        J=lambda V,k:V[m['joints'][k]].mean(0)
        # 放大頭（以頸根為軸）、手（以手腕為軸）
        hd=[s.kid[k] for k in('head','eye.L','eye.R')]; wh=W[:,hd].sum(1); nk=W[:,s.kid['neck01']]
        # 表情單元（先在原尺寸算）
        s.D={}
        for k,u in UNITS.items():
            D=np.zeros((n,3))
            for q,w in u.items(): i,d=mh.unit(q); D[i]+=d*w
            s.D[k]=D
        D=np.zeros((n,3))
        for q in('cheek/l-cheek-volume-incr','cheek/r-cheek-volume-incr'): i,d=mh.target(q); D[i]+=d*2.2
        s.D['puff']=D
        hs=cfg.get('head',1.2); pv=J(V,'head____head')+np.array([0,-.25,0]); sc=np.array([hs*cfg.get('headw',1),hs*cfg.get('headh',1),hs]); w=(wh+nk*.35)[:,None]; w=np.clip(w,0,1); V=V+w*((V-pv)*(sc-1)); 
        for k in s.D: s.D[k]=s.D[k]*(1+w*(sc-1))
        for sd in('.L','.R'):
            ix=[s.kid[b+sd] for b in['wrist']+FING]; ww=W[:,ix].sum(1)[:,None]; p=J(V,'wrist'+sd+'____head'); V=V+ww*(V-p)*(cfg.get('hand',1.14)-1)
        if cfg.get('eyebig'):  # 眼睛再放大（以眼球為軸，範圍漸層）
            for sd in('.L','.R'):
                e=J(V,'eye'+sd+'____head'); r=np.linalg.norm((V-e)*np.array([1,1.25,.8]),axis=1); f=np.clip(1-(r-.18*hs)/(.36*hs),0,1); f=f*f*(3-2*f)*(wh>.5); k=cfg['eyebig']; V=V+(f[:,None]*(V-e))*k
                for q in s.D: s.D[q]=s.D[q]*(1+f[:,None]*k)
        if cfg.get('fn'): V=cfg['fn'](s,V)
        s.V=V; s.J={k:J(V,k) for k in m['joints']}; import fit; s.W=fit.softshoulder(s); s.parts=[]; s.N=vnorm(V[:],tri4(a['faceVerts'].reshape(-1,4).astype(int)))
        s.tree=None
    # --- 部件 ---
    def add(s,name,P,T,UV,Tu,tex,W,M=None,flat=False,**k): s.parts.append(dict(name=name,P=P,T=T,UV=UV,Tu=Tu,tex=tex,W=W,M=M or {},flat=flat,**k))
    def body(s,hide,skin,arms=True,chest=True,ymin=-1e9,xmax=1e9):
        a=s.a; fv=a['faceVerts'].reshape(-1,4).astype(int); fu=a['faceUVs'].reshape(-1,4).astype(int); uv=a['uvs'].reshape(-1,2).astype('f8').copy(); uv[:,1]=1-uv[:,1]; r=a['regions']
        ok=(fv<13380).all(1)&(r[fv]!=255).all(1)&~(hide[fv].all(1))&(s.V[fv][:,:,1].min(1)>ymin); 
        if not s.c.get('legs'): ok&=~np.isin(r[fv],(7,8,9)).any(1)
        fv,fu=fv[ok],fu[ok]; c=uv[fu].mean(1); face=c[:,0]>.632; rg_=r[fv]; hand=(rg_==6).any(1); face&=~hand
        gum=(c[:,1]>.84)&(c[:,0]>.74)&(c[:,1]<1)&~hand&(rg_<=1).all(1)  # 口腔內壁
        eyein=(c[:,0]<.17)&(c[:,1]>.35)&(c[:,1]<.47); face&=~gum; hand&=~gum; rest=~(face|hand|gum|eyein)
        M={k:D for k,D in s.D.items()}
        for nm,q,tw in(('face',face,1000),('hand',hand,620),('trunk',rest,520),('gum',gum|eyein,90)):
            if q.sum()==0: continue
            if nm=='gum':
                k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); mo=s.lm()['mouth']; c0=np.array([0,mo[1],mo[2]-.5*k]); sh=np.array([.62,.80,.86]); g=(s.V[:,1]<mo[1]+.9*k)[:,None]; lip=np.intersect1d(np.unique(fv[q]),np.unique(fv[face])); lip=lip[s.V[lip][:,1]<mo[1]+.9*k]; dl=cKDTree(s.V[lip]).query(s.V)[0] if len(lip) else np.full(len(s.V),9.); f=np.clip(dl/(s.c.get('gumr',.34)*k),0,1)[:,None]; f=f*f*(3-2*f); VS=c0+(s.V-c0)*sh+[0,0,-.10*k]; VG=np.where(g,s.V*(1-f)+VS*f,s.V); s.add(nm,VG,tri4(fv[q]),uv,tri4(fu[q]),skin,s.W,{a:np.where(g,b*(1-f)+b*sh*f,b) for a,b in M.items()},width=tw,ink=0,mat=.75); print('口腔接縫',len(lip)); continue
            s.add(nm,s.V,tri4(fv[q]),uv,tri4(fu[q]),skin,s.W,M,width=tw,skin=1)
    def proxy(s,f,tex,cut=None,keep=None,push=0,name=None,**k):
        m,a,P,R,W=mh.proxy(f,s.V); T,Tu=tris(a['faceSizes'],a['faceVerts'].astype(int),a['faceUVs'].astype(int)); uv=a['uvs'].reshape(-1,2).astype('f8').copy(); uv[:,1]=1-uv[:,1]
        Wp=(s.W[R]*W[...,None]).sum(1); Wp=np.clip(Wp,0,None); Wp/=Wp.sum(1,keepdims=True); M={q:(D[R]*W[...,None]).sum(1) for q,D in s.D.items()}
        if push: P=P+vnorm(P,T)*push
        if cut is not None: ok=cut(P[T].mean(1)); T,Tu=T[ok],Tu[ok]
        hide=np.zeros(19158,bool); hide[a['deleteVerts'].astype(int)]=True; 
        if tex is not None: s.add(name or f,P,T,uv,Tu,tex,Wp,M,**k)
        return P,T,uv,Tu,Wp,M,hide
    def bind(s,P,k=6,only=None):
        """任意點依附到最近的皮膚（權重與表情都跟著走）"""
        idx=np.where((np.arange(19158)<13380)&(s.a['regions']!=255)&(only if only is not None else True))[0]; d,i=cKDTree(s.V[idx]).query(P,k); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); i=idx[i]
        return (s.W[i]*w[...,None]).sum(1),{q:(D[i]*w[...,None]).sum(1) for q,D in s.D.items()}
    def rigid(s,P,bone): W=np.zeros((len(P),len(s.keep)),'f4'); W[:,s.kid[bone]]=1; return W
    # --- 合成 ---
    def finish(s,name,size=2048,bvh=True):
        import fit; t0=time.time()
        if s.c.get('hide',1): fit.hideskin(s); fit.hidecloth(s)
        VP=[];VN=[];VU=[];VW=[];VC=[];VT=[];VM={k:[] for k in MORPH}; off=0; crops=[]
        for p in s.parts:
            used=p['T'].reshape(-1); key=used.astype(np.int64)*10000019+p['Tu'].reshape(-1); u,first,inv=np.unique(key,return_index=True,return_inverse=True); vi=used[first]; ui=p['Tu'].reshape(-1)[first]; n=p.get('N') if p.get('N') is not None else vnorm(p['P'],p['T'])
            if p.get('smooth'): n=p['smooth'](p['P'],n)
            uv=p['UV'][ui]; lo,hi=uv.min(0),uv.max(0); tex=p['tex']; H,W=tex.shape[:2]; pad=3/np.array([W,H]); lo2=np.clip(lo-pad,0,1); hi2=np.clip(hi+pad,0,1)
            if p.get('tile'): lo2,hi2=np.zeros(2),np.ones(2)
            x0,y0=(lo2*[W,H]).astype(int); x1,y1=np.ceil(hi2*[W,H]).astype(int); c=tex[y0:y1,x0:x1]; tw=p.get('width',256); r=min(1.6,tw/max(1,(x1-x0))); cw,ch=max(4,int((x1-x0)*r)),max(4,int((y1-y0)*r))
            c=cv2.resize(c,(cw,ch),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC); crops.append(dict(im=c,x0=x0/W,y0=y0/H,sx=(x1-x0)/W,sy=(y1-y0)/H,uv=uv,n=len(vi)))
            VP.append(p['P'][vi]); VN.append(n[vi]); VW.append(p['W'][vi]); 
            for k in MORPH: VM[k].append(p['M'][k][vi] if k in p['M'] else np.zeros((len(vi),3)))
            col=np.zeros((len(vi),4)); col[:,0]=1; col[:,1]=p.get('ink',1.)*(1-.92*np.clip((n[vi][:,2]-.25)/.4,0,1)*(p['name']=='face')); 
            if p['name']=='face': k_=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); mo=s.lm()['mouth']; q_=p['P'][vi]; col[:,1]*=np.clip((np.hypot((q_[:,0]-mo[0])/1.0,(q_[:,1]-mo[1])/.95)/k_-.62)/.3,0,1)*(q_[:,2]>mo[2]-1.1*k_)+(q_[:,2]<=mo[2]-1.1*k_)
            if p['name']=='gum': col[:,1]=0
            if p.get('skin') and hasattr(s,'_ink') and p['name'] in('trunk','hand','face'): col[:,1]*=s._ink[vi]
            if p.get('inkv') is not None and len(p['inkv'])==len(p['P']): col[:,1]*=p['inkv'][vi]
            col[:,2]=p.get('gloss',0.); col[:,3]=p.get('mat',0); VC.append(col); VT.append(inv.reshape(-1,3)+off); off+=len(vi)
        P=np.concatenate(VP); N=np.concatenate(VN); W=np.concatenate(VW); C=np.concatenate(VC); T=np.concatenate(VT); M={k:np.concatenate(v) for k,v in VM.items()}
        # 圖集：矮架式裝箱
        order=sorted(range(len(crops)),key=lambda i:-crops[i]['im'].shape[0]); k=1.0
        while True:
            x=y=h=2; ok=True; pos={}
            for i in order:
                ih,iw=[max(4,int(v*k)) for v in crops[i]['im'].shape[:2]]
                if x+iw+4>size: x=2; y+=h+4; h=0
                if y+ih+4>size or iw+4>size: ok=False; break
                pos[i]=(x,y,iw,ih); x+=iw+4; h=max(h,ih)
            if ok: break
            k*=.96
        A=np.zeros((size,size,4),'u1'); A[...,3]=255; UV=np.zeros((len(P),2)); o=0
        for i,c in enumerate(crops):
            x,y,iw,ih=pos[i]; im=cv2.resize(c['im'],(iw,ih),interpolation=cv2.INTER_AREA) if (iw,ih)!=c['im'].shape[1::-1] else c['im']
            if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,'u1')])
            e=cv2.copyMakeBorder(im,2,2,2,2,cv2.BORDER_REPLICATE); A[y-2:y+ih+2,x-2:x+iw+2]=e
            q=(c['uv']-[c['x0'],c['y0']])/[c['sx'],c['sy']]; UV[o:o+c['n']]=(np.clip(q,0,1)*[iw,ih]+[x,y])/size; o+=c['n']
        # 遮蔽
        ao=np.ones(len(P))
        if bvh: ao=occl(P,N,T); 
        C[:,0]=ao
        # 前四個權重
        ix=np.argsort(-W,1)[:,:4]; w4=np.take_along_axis(W,ix,1); w4/=w4.sum(1,keepdims=True)
        # 骨頭
        par=[];jp=[]
        for b in s.keep:
            q=s.par[b]
            while q and q not in s.kid: q=s.par[q]
            par.append(s.kid[q] if q else -1); jp.append((s.J[b+'____head']*S).round(5).tolist())
        tips={f'finger{f}-3{sd}':(s.J[f'finger{f}-3{sd}____tail']*S).round(5).tolist() for f in range(1,6) for sd in('.L','.R')}
        write(OUT+name+'.bin',P*S,N,UV,ix,w4,C,T,{k:v*S for k,v in M.items()},dict(bones=s.keep,par=par,jp=jp,tips=tips,lm={k:(v*S).round(4).tolist() for k,v in s.lm().items()},extra=s.c.get('extra',{})))
        cv2.imwrite(OUT+name+'.webp',A if (A[...,3]<250).any() else A[...,:3],[cv2.IMWRITE_WEBP_QUALITY,86]); print(name,'頂點',len(P),'面',len(T),'圖集縮放 %.2f'%k,os.path.getsize(OUT+name+'.bin')//1000,'KB',os.path.getsize(OUT+name+'.webp')//1000,'KB','%.0f 秒'%(time.time()-t0)); return A,UV,P,T
    def lm(s):
        V=s.V; f=lambda q:V[np.abs(mh.target(q)[1]).max(1).argmax()*0+mh.target(q)[0][np.abs(mh.target(q)[1]).max(1).argmax()]]
        return dict(eyeL=s.J['eye.L____head'],eyeR=s.J['eye.R____head'],nose=f('nose/nose-point-up'),mouth=(f('mouth/mouth-upperlip-volume-incr')+f('mouth/mouth-lowerlip-volume-incr'))/2,top=V[V[:13380,1].argmax()],chin=f('chin/chin-height-incr'),chest=(s.J['spine01____head']+[0,-.4,1.2]))
def occl(P,N,T,rays=56,dist=3.2):
    import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
    b=BVHTree.FromPolygons([tuple(p) for p in P],[tuple(int(x) for x in t) for t in T]); r=np.random.default_rng(3); k=np.arange(rays)+.5; ph=np.arccos(1-k/rays*.97); th=np.pi*(1+5**.5)*k; d=np.stack([np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)],1); u,inv=np.unique(np.round(np.hstack([P,N]),3),axis=0,return_inverse=True); inv=inv.reshape(-1); o=np.zeros(len(u))
    for i,q in enumerate(u):
        n=q[3:]; t=np.cross(n,[0,1,0] if abs(n[1])<.9 else [1,0,0]); t/=np.linalg.norm(t)+1e-9; bt=np.cross(n,t); D=d[:,0:1]*t+d[:,1:2]*bt+d[:,2:3]*n; p=Vector(q[:3]+n*.035); h=0
        for j in range(rays):
            z=b.ray_cast(p,Vector(D[j]),dist)
            if z[0] is not None: h+=(1-z[3]/dist)**.6
        o[i]=1-h/rays
    return np.clip(o,0,1)[inv]
def write(f,P,N,UV,ix,w4,C,T,M,meta):
    lo,hi=P.min(0),P.max(0); q=((P-lo)/(hi-lo)*65535+.5).astype('<u2'); n=np.clip(np.round(N*127),-127,127).astype('i1'); uv=np.clip(np.round(UV*65535),0,65535).astype('<u2'); w=np.round(w4*255).astype(int); w[:,0]+=255-w.sum(1); w=np.clip(w,0,255).astype('u1'); c=np.clip(np.round(C*255),0,255).astype('u1')
    B=bytearray(); H=dict(n=len(P),t=len(T),lo=lo.round(6).tolist(),hi=hi.round(6).tolist(),at={},morph={},**meta)
    def put(k,a): 
        while len(B)%4: B.append(0)
        H['at'][k]=[len(B),int(a.size)]; B.extend(a.tobytes())
    put('p',q); put('n',np.hstack([n,np.zeros((len(n),1),'i1')])); put('u',uv); put('b',ix.astype('u1')); put('w',w); put('c',c); put('i',T.astype('<u2' if len(P)<65536 else '<u4'))
    for k,d in M.items():
        a=np.abs(d).max(1); i=np.where(a>2e-5)[0]
        if len(i)==0: continue
        sc=np.abs(d).max(); H['morph'][k]=[float(sc)/32767,len(i)]; put('mi_'+k,i.astype('<u2')); put('md_'+k,np.round(d[i]/sc*32767).astype('<i2'))
    h=json.dumps(H,separators=(',',':')).encode(); h+=b' '*((4-len(h)%4)%4); open(f,'wb').write(b'CHR1'+struct.pack('<I',len(h))+h+bytes(B))

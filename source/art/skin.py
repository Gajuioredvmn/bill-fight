# 臉與手的皮膚：以 CC0 皮膚為底，照臉部部位（3D 位置）重新上色、加重、厚塗
import numpy as np, cv2, mh, paint
from build import imread,hexc,tri4,vnorm
X0,Y0,X1,Y1=.632,.165,1.0,.875
def tmask(names,p=1.):
    m=np.zeros(19158)
    for n in names: i,d=mh.target(n); a=np.linalg.norm(d,axis=1); m[i]=np.maximum(m[i],a/a.max())
    return m**p
def umask(names):
    m=np.zeros(19158)
    for n in names: i,d=mh.unit(n); a=np.linalg.norm(d,axis=1); m[i]=np.maximum(m[i],a/a.max())
    return m
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def mix(im,c,m): return im*(1-m[...,None])+np.asarray(c,'f4')*m[...,None]
def mul(im,c,m): return im*(1-m[...,None]*(1-np.asarray(c,'f4')))
def build(s,base='skin_middleage_asian_female.jpg',tone='#eab48c',sat=1.0,contrast=1.5,wr=1.0,lip=None,liph=.55,blush=None,blusha=.35,shadow=None,liner=.0,beard=0,beardc='#5a6a78',nose=0,brow=None,tan=0,extra=None,seed=1):
    src=imread(base).astype('f4')/255; H,W=src.shape[:2]; bare=imread(base.replace('.jpg','_bare.jpg')).astype('f4')/255 if 0 else src
    a=s.a; fv=a['faceVerts'].reshape(-1,4).astype(int); fu=a['faceUVs'].reshape(-1,4).astype(int); uv=a['uvs'].reshape(-1,2).astype('f8').copy(); uv[:,1]=1-uv[:,1]
    # 膚色對齊
    x0,y0,x1,y1=int(X0*W),int(Y0*H),int(X1*W),int(Y1*H); cheek=src[int(.52*H):int(.60*H),int(.86*W):int(.90*W)].reshape(-1,3).mean(0); hnd=src[int(.86*H):int(.92*H),int(.41*W):int(.46*W)].reshape(-1,3).mean(0); t=hexc(tone)
    out=src*(t/hnd); c=src[y0:y1,x0:x1]*(t/cheek)
    # 加重明暗
    def punch(z,k,wk):
        b=cv2.GaussianBlur(z,(0,0),40); d=cv2.GaussianBlur(z,(0,0),1.2)-cv2.GaussianBlur(z,(0,0),9); return np.clip(t*.0+b+(z-b)*k+d*wk,0,1.2)
    c=punch(c,contrast,wr*1.6); out=punch(out,1.25,.8)
    h,w=c.shape[:2]; q=(fv<13380).all(1); fc=uv[fu].mean(1); f=q&(fc[:,0]>X0-.01)&(fc[:,1]>Y0-.02)&(fc[:,1]<Y1+.02)&~((fc[:,1]>.84)&(fc[:,0]<.99)); T=tri4(fv[f]);Tu=tri4(fu[f]); used,inv=np.unique(T.reshape(-1).astype(np.int64)*100003+Tu.reshape(-1),return_inverse=True); vi=(used//100003).astype(int); ui=(used%100003).astype(int)
    e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); R=(s.V-e)/k  # 以兩眼間距為單位的臉部座標
    mk=dict(lipU=tmask(['mouth/mouth-upperlip-volume-incr']),lipL=tmask(['mouth/mouth-lowerlip-volume-incr']),cheek=tmask(['cheek/l-cheek-volume-incr','cheek/r-cheek-volume-incr']),nose=tmask(['nose/nose-point-width-incr','nose/nose-point-up']),bag=tmask(['eyes/l-eye-bag-incr','eyes/r-eye-bag-incr']),lid=umask(['eye-left-closure','eye-right-closure']),laugh=tmask(['mouth/mouth-laugh-lines-in','mouth/mouth-laugh-lines-out']))
    ein=q&(fc[:,0]<.17)&(fc[:,1]>.35)&(fc[:,1]<.47); rm=np.intersect1d(np.unique(fv[ein]),np.unique(fv[f])); rim=np.zeros(19158); rim[rm[R[rm][:,1]>-.02]]=1; mk['rim']=rim; print('眼皮邊',len(rm))
    A=np.stack([R[:,0],R[:,1],R[:,2],s.N[:,0],s.N[:,1],s.N[:,2]]+list(mk.values()),1)[vi]; UVc=(uv[ui]-[X0,Y0])/[X1-X0,Y1-Y0]; G,cov=paint.raster(UVc,inv.reshape(-1,3),A,w,h); x,y,z,nx,ny,nz=[G[...,i] for i in range(6)]; mk={k2:G[...,6+i] for i,k2 in enumerate(mk)}; ax=np.abs(x); L=s.lm(); ry=lambda p:(p-e)/k
    my=ry(L['mouth'])[1]; ny_=ry(L['nose'])[1]; ch=ry(L['chin'])[1]; s.face=dict(e=e,k=k,mouth=my,nose=ny_,chin=ch); ei=ry(s.J['eye.L____head'])
    # 大筆明暗：眼窩、鼻翼、嘴角、下顎冷，額頭黃，臉頰鼻頭耳朵紅
    warm=np.array([.62,.66,1.0]); 
    c=mul(c,[1.0,1.0,1.04],np.ones_like(x)); c=mul(c,[.60,.62,.86],.55*np.exp(-((ax-ei[0])/.42)**2-((y-.02)/.24)**2)*(z>-.5)); c=mul(c,[.55,.60,.92],.35*ss(.25,.9,mk['cheek'])); c=mul(c,[.50,.52,.92],(.30+nose)*ss(.35,.9,mk['nose'])); c=mul(c,[.55,.6,.95],.5*ss(.86,1.02,ax/ (np.abs(ry(s.V[:13380])[:,0]).max()+1e-6))*(np.abs(y+.25)<.7)); c=mul(c,[.86,.98,1.0],.35*ss(.35,.8,y)*(z>-.9)); c=mul(c,[.92,.88,.80],.30*ss(my+.05,ch-.1,y)*(y<my-.05)*(z>-1.4))
    if beard: 
        bm=ss(.02,-.12,y-(ny_-.12))*(z>-1.25)*ss(1.25,.9,ax)*(y>ch-.55); bm*=1-ss(.3,.7,np.maximum(mk['lipU'],mk['lipL'])); rr=np.random.default_rng(seed).normal(0,1,(h,w)).astype('f4'); rr=cv2.GaussianBlur(rr,(0,0),1.1); rr/=rr.std(); c=mix(c,hexc(beardc),np.clip(bm*beard*(.55+.30*rr),0,.85))
    # 皺紋：低頻法線變化不夠，直接用暗線加重法令紋、眼袋
    c=mul(c,[.50,.52,.78],.45*wr*ss(.55,1,mk['laugh'])*(y>my-.25)*(y<ny_+.1)*0); 
    lipm=np.maximum(ss(.18,.5,mk['lipU']),ss(.18,.5,mk['lipL']))*(np.abs(y-my)<.34)*(ax<.75)
    if lip: 
        g=np.clip((cv2.cvtColor(c.astype('f4'),cv2.COLOR_BGR2GRAY)/.55),.45,1.35)[...,None]; c=c*(1-lipm[...,None]*liph)+(hexc(lip)*g)*(lipm[...,None]*liph)
    else: c=mul(c,[.62,.60,.95],lipm*.55)
    # 眼皮：原圖的睫毛陰影拉開會變一坨黑，先補回膚色，只在邊緣留一條細線
    ld=ss(.16,.36,mk['lid'])*(np.abs(y)<.40)*(z>-1.)*(y>-.16); lt=np.asarray(hexc(tone),'f4')*np.array([.86,.80,.88],'f4'); dk=ss(.92,.62,c.mean(-1)/lt.mean()); c=mix(c,lt,np.clip(ld*dk,0,1)*.92); c=mix(c,hexc('#2a1512'),ss(.385,.445,mk['lid'])*(np.abs(y)<.4)*(z>-1.)*.95)
    if shadow: sm=np.exp(-((ax-ei[0])/.36)**4)*ss(.02,.12,y)*ss(.42,.20,y)*(z>-.9); c=mix(c,hexc(shadow),np.clip(sm*.78,0,1))
    if blush: bl=np.exp(-((ax-.86)/.34)**2-((y+.52)/.26)**2)*(z>-1.2); c=mix(c,hexc(blush),bl*blusha)
    if liner: 
        lm=ss(.80,.97,mk['lid'])*(np.abs(y)<.3); c=mix(c,hexc('#1a1014'),lm*liner)
    if extra: c=extra(c,dict(x=x,y=y,z=z,ax=ax,ei=ei,my=my,ny=ny_,ch=ch,ss=ss,mix=mix,mul=mul,mk=mk,nx=nx,ny_=ny,nz=nz,hexc=hexc,h=h,w=w,face=s.face))
    c=np.clip(c,0,1); c8=paint.kuwahara((c*255).astype('u1'),6,80,2.2); c8=cv2.addWeighted(c8,1.35,cv2.GaussianBlur(c8,(0,0),3),-.35,0)
    out=np.clip(out,0,1); 
    if tan: out*=np.array([1-tan*1.2,1-tan*.8,1-tan*.3])
    o8=(out*255).astype('u1'); hx0,hy0,hx1,hy1=int(.36*W),int(.79*H),int(.845*W),H; hp=cv2.resize(o8[hy0:hy1,hx0:hx1],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); hp=paint.kuwahara(hp,4,70,1.8); o8[hy0:hy1,hx0:hx1]=cv2.resize(hp,(hx1-hx0,hy1-hy0),interpolation=cv2.INTER_CUBIC)
    tr=cv2.resize(o8[:int(.36*H),:int(.8*W)],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); tr=paint.kuwahara(tr,4,70,2); o8[:int(.36*H),:int(.8*W)]=cv2.resize(tr,(int(.8*W),int(.36*H)))
    # 口腔
    gx0,gy0=int(.74*W),int(.845*H); g=o8[gy0:,gx0:int(.985*W)]; sg=src[gy0:,gx0:int(.985*W)]; rd=cv2.dilate(((sg[...,2]-sg[...,1])>.30).astype('u1'),np.ones((9,9),'u1'))>0; rd[:,:max(0,int(.756*W)-gx0)]=False; g[rd]=np.array([34,22,96],'u1') 
    hand_keep=o8.copy(); o8[y0:y1,x0:x1]=np.where((cov>0)[...,None],c8,cv2.GaussianBlur(c8,(0,0),2)); return o8

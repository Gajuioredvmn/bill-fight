# 厚塗：各向異性 Kuwahara（油畫筆觸）、UV 光柵化、筆觸雜訊
import numpy as np, cv2, numba as nb
@nb.njit(cache=True,fastmath=True)
def _raster(uv,tri,attr,W,H,out,cov):
    K=attr.shape[1]
    for t in range(tri.shape[0]):
        a,b,c=tri[t]; x0,y0=uv[a,0]*W,uv[a,1]*H; x1,y1=uv[b,0]*W,uv[b,1]*H; x2,y2=uv[c,0]*W,uv[c,1]*H
        d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(d)<1e-9: continue
        xa=max(0,int(np.floor(min(x0,x1,x2)-1))); xb=min(W-1,int(np.ceil(max(x0,x1,x2)+1))); ya=max(0,int(np.floor(min(y0,y1,y2)-1))); yb=min(H-1,int(np.ceil(max(y0,y1,y2)+1)))
        for y in range(ya,yb+1):
            for x in range(xa,xb+1):
                px=x+.5; py=y+.5; l0=((y1-y2)*(px-x2)+(x2-x1)*(py-y2))/d; l1=((y2-y0)*(px-x2)+(x0-x2)*(py-y2))/d; l2=1-l0-l1; m=min(l0,l1,l2)
                if m<-.0005 and cov[y,x]>=1: continue
                if m<-.6: continue
                if m<-.0005:
                    q=1+m*.5
                    if q<=cov[y,x]: continue
                    cov[y,x]=q
                else: cov[y,x]=2
                for k in range(K): out[y,x,k]=l0*attr[a,k]+l1*attr[b,k]+l2*attr[c,k]
def raster(uv,tri,attr,W,H):
    """uv 0..1（y 向下），回傳 H×W×K 與覆蓋"""
    out=np.zeros((H,W,attr.shape[1]),'f4'); cov=np.zeros((H,W),'f4'); _raster(uv.astype('f8'),tri.astype('i8'),attr.astype('f8'),W,H,out,cov); return out,cov
@nb.njit(cache=True,fastmath=True,parallel=False)
def _kuwa(im,ang,ani,R,q,out):
    H,W,_=im.shape
    for y in range(H):
        for x in range(W):
            a=ang[y,x]; e=ani[y,x]; ca,sa=np.cos(a),np.sin(a); rl=R*(1+e*.9); rs=R/(1+e*.9); m=np.zeros((8,4)); s=np.zeros((8,3)); n=int(np.ceil(rl))
            for dy in range(-n,n+1):
                yy=min(H-1,max(0,y+dy))
                for dx in range(-n,n+1):
                    u=(ca*dx+sa*dy)/rl; v=(-sa*dx+ca*dy)/rs; r2=u*u+v*v
                    if r2>1: continue
                    xx=min(W-1,max(0,x+dx)); w0=np.exp(-3.0*r2); th=np.arctan2(v,u)
                    for k in range(8):
                        d=th-k*np.pi/4; d=d-2*np.pi*np.round(d/(2*np.pi)); 
                        if abs(d)>np.pi/4: continue
                        w=w0*(1-abs(d)/(np.pi/4)); m[k,3]+=w
                        for c in range(3): p=im[yy,xx,c]; m[k,c]+=p*w; s[k,c]+=p*p*w
            tw=0.0; r=np.zeros(3)
            for k in range(8):
                if m[k,3]<=1e-6: continue
                sg=0.0
                for c in range(3): mu=m[k,c]/m[k,3]; sg+=abs(s[k,c]/m[k,3]-mu*mu)
                w=1/(1+(sg*q)**4)
                tw+=w
                for c in range(3): r[c]+=w*m[k,c]/m[k,3]
            for c in range(3): out[y,x,c]=r[c]/max(tw,1e-9)
def kuwahara(img,R=5,q=90.,sig=2.4,flow=None):
    """img uint8 BGR；R 筆刷半徑（像素）"""
    im=img.astype('f4')/255; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); gx,gy=cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1)
    E,F,G=[cv2.GaussianBlur(z,(0,0),sig) for z in(gx*gx,gx*gy,gy*gy)]; d=np.sqrt((E-G)**2+4*F*F); l1=(E+G+d)/2; l2=(E+G-d)/2; ang=np.arctan2(l1-E,-F+1e-12)  # 沿著邊緣
    ang=np.where(np.abs(F)<1e-12,np.where(E>G,np.pi/2,0),np.arctan2(-F,l1-G+1e-12)+0*ang); ang=.5*np.arctan2(2*F,E-G)+np.pi/2; ani=np.where(l1+l2>1e-9,(l1-l2)/(l1+l2+1e-9),0).astype('f4')
    if flow is not None: k=np.clip(l1*4000,0,1)[...]; ang=np.where(k<.35,flow,ang)
    out=np.zeros_like(im); _kuwa(im.astype('f8'),ang.astype('f8'),ani.astype('f8'),float(R),float(q),out); return (np.clip(out,0,1)*255+.5).astype('u1')
def brush_noise(W,H,seed=1,ln=26,wd=5,n=9000,ang=None):
    """一筆一筆的灰階筆觸圖（0..1），可平鋪"""
    r=np.random.default_rng(seed); o=np.full((H,W),.5,'f4')
    for i in range(n):
        x,y=r.uniform(0,W),r.uniform(0,H); a=(r.normal(.6,.5) if ang is None else ang+r.normal(0,.35)); L=ln*r.uniform(.6,1.4); w=wd*r.uniform(.6,1.4); v=np.clip(r.normal(.5,.2),0,1); p=np.array([[-L,-w*.5],[-L*.6,-w],[L*.7,-w*.8],[L,0],[L*.6,w*.8],[-L*.7,w]])*.5; c,s=np.cos(a),np.sin(a); q=p@np.array([[c,s],[-s,c]])+[x,y]
        for ox in(-W,0,W):
            for oy in(-H,0,H):
                z=(q+[ox,oy]); 
                if z[:,0].max()<0 or z[:,0].min()>W or z[:,1].max()<0 or z[:,1].min()>H: continue
                cv2.fillPoly(o,[np.round(z*16).astype(np.int32)],float(v),cv2.LINE_AA,4)
    return cv2.GaussianBlur(o,(0,0),.7)

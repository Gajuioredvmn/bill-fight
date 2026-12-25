# 介面與特效的手繪圖：爆炸、箭頭、筆刷、帳單條、皮夾、木牌…
import sys; sys.path.insert(0,'/home/claude/w/art')
from setkit import *
import cv2,json,math
from PIL import Image,ImageDraw
SP={}
def noise(w,h,s,seed): r=np.random.default_rng(seed); n=r.normal(0,1,(max(2,h//s+2),max(2,w//s+2))).astype('f4'); n=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); return n
def wob(m,a=2.2,s=14,seed=1):
    h,w=m.shape; x,y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4')); return cv2.remap(m,x+noise(w,h,s,seed)*a,y+noise(w,h,s,seed+9)*a,cv2.INTER_LINEAR)
def mask(w,h,f,k=3): im=Image.new('L',(w*k,h*k),0); f(ImageDraw.Draw(im),k); return np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4')/255
def hexf(c): return np.array(rgb(c),'f4')/255
def fill(w,h,c1,c2,seed=1,ang=None,am=.5):
    b=paint.brush_noise(w,h,seed,26,5,max(400,w*h//40),ang); y=np.linspace(0,1,h,dtype='f4')[:,None]; t=np.clip(y+(b-.5)*am*1.8,0,1)[...,None]; return hexf(c1)*(1-t)+hexf(c2)*t
def P(m,c1,c2,ink=4,inkc='#2a0c12',outer=0,oc='#fff3d6',seed=1,hi=None,am=.5,wo=1.6):
    h,w=m.shape; m=wob(m,wo,16,seed); col=fill(w,h,c1,c2,seed,am=am)
    if hi is not None: col=col*(1-hi[1][...,None])+hexf(hi[0])*hi[1][...,None]
    A=m.copy(); R=col*m[...,None]
    def grow(q,r): k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); return cv2.GaussianBlur(cv2.dilate(q,k),(0,0),.8)
    if ink: g=grow(m,ink); g=np.clip(g+0*g,0,1); g2=wob(g,1.1,10,seed+3); g=np.maximum(g2,m); R=R+hexf(inkc)*(g*(1-m))[...,None]; A=g
    if outer: g=np.maximum(grow(A,outer),A); R=R+hexf(oc)*(g*(1-A))[...,None]; A=g
    out=np.dstack([R/np.maximum(A,1e-3)[...,None],A]); return (np.clip(out,0,1)*255+.5).astype('u1')
def over(a,b,x=0,y=0):
    A=a.astype('f4')/255; B=b.astype('f4')/255; h,w=B.shape[:2]; s=A[y:y+h,x:x+w]; al=B[...,3:]; o=al+s[...,3:]*(1-al); s[...,:3]=np.where(o>1e-4,(B[...,:3]*al+s[...,:3]*s[...,3:]*(1-al))/np.maximum(o,1e-4),0); s[...,3:]=o; A[y:y+h,x:x+w]=s; return (A*255+.5).astype('u1')
def star(n,r0,r1,seed,cx,cy,sx=1,sy=1):
    r=np.random.default_rng(seed); Q=[]
    for i in range(n*2): a=i*np.pi/n+r.uniform(-.09,.09); q=(r1*r.uniform(.82,1.12) if i%2==0 else r0*r.uniform(.85,1.1)); Q.append((cx+np.cos(a)*q*sx,cy+np.sin(a)*q*sy))
    return Q
def add(n,im): SP[n]=im
for j,(n,sd) in enumerate(((13,3),(11,8),(15,14))):
    W=320; a=P(mask(W,W,lambda d,k:d.polygon([(x*k,y*k) for x,y in star(n,82,146,sd,160,160)],fill=255)),'#e8301f','#b3131c',5,seed=sd); b=P(mask(W,W,lambda d,k:d.polygon([(x*k,y*k) for x,y in star(n,62,116,sd,160,160)],fill=255)),'#ffcf33','#ff9a1f',0,seed=sd+1); c=P(mask(W,W,lambda d,k:d.polygon([(x*k,y*k) for x,y in star(n,36,76,sd+2,160,160)],fill=255)),'#fffbe8','#fff0b8',0,seed=sd+2); add('burst%d'%j,over(over(a,b),c))
# 冷色（假動作打空、早了）
W=260; a=P(mask(W,W,lambda d,k:d.polygon([(x*k,y*k) for x,y in star(9,58,112,5,130,130)],fill=255)),'#5fb7d8','#2f6f9f',4,seed=5); b=P(mask(W,W,lambda d,k:d.polygon([(x*k,y*k) for x,y in star(9,34,72,6,130,130)],fill=255)),'#eafaff','#bfe8f6',0,seed=6); add('burstB',over(a,b))
# 箭頭（往左），其他方向轉
def arrow(c1,c2,seed):
    w,h=220,180; pts=[(12,90),(104,14),(98,58),(206,50),(200,128),(100,124),(108,168)]; m=mask(w,h,lambda d,k:d.polygon([(x*k,y*k) for x,y in pts],fill=255)); hi=mask(w,h,lambda d,k:d.polygon([(x*k,y*k) for x,y in [(26,88),(96,30),(92,62),(196,56),(196,74),(88,82)]],fill=255)); return P(m,c1,c2,6,outer=5,seed=seed,hi=('#fff6c8',wob(hi,2,14,seed)*.75))
add('arrow',arrow('#ffd23a','#f59a1c',3)); add('arrowG',arrow('#d8d2c8','#9a94a0',4))
# 手掌（按住）
def palm(d,k):
    def cap(a,b,r): d.line([(a[0]*k,a[1]*k),(b[0]*k,b[1]*k)],fill=255,width=int(2*r*k)); [d.ellipse(((q[0]-r)*k,(q[1]-r)*k,(q[0]+r)*k,(q[1]+r)*k),fill=255) for q in(a,b)]
    cap((74,96),(60,44),12); cap((96,90),(92,30),13); cap((118,92),(124,34),12.5); cap((138,104),(152,56),11); cap((62,138),(32,104),13); d.rounded_rectangle((56*k,84*k,150*k,172*k),30*k,fill=255)
add('palm',P(mask(190,200,palm),'#ffe0bd','#f0a878',6,outer=5,seed=7))
# 筆刷條
def stroke(w,h,seed,c1,c2,dry=.55):
    r=np.random.default_rng(seed); y=np.linspace(-1,1,h,dtype='f4')[:,None]; x=np.linspace(0,1,w,dtype='f4')[None]; hairs=cv2.resize(r.normal(0,1,(h//2,24)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(r.normal(0,1,(h//3,6)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*.5
    edge=1-np.abs(y+noise(w,h,60,seed)*.05)**6*1.0; a=np.clip((edge-.12+hairs*.10)*5,0,1); st=np.clip((x-.012-(.03*(1+noise(w,h,9,seed+2))*.5))*46,0,1); en=1-np.clip((x-(.80+.10*hairs))*7,0,1); al=a*st*np.clip(en+(hairs>.5*dry)*np.clip(1-(x-.9)*12,0,1)*.8,0,1); c=fill(w,h,c1,c2,seed,0.,.7); return (np.clip(np.dstack([c,al]),0,1)*255+.5).astype('u1')
add('strokeK',stroke(560,120,3,'#2a1016','#14070c')); add('strokeR',stroke(560,120,5,'#d8261f','#a5121a')); add('strokeY',stroke(560,120,8,'#ffd23a','#f2a01f')); add('strokeB',stroke(560,120,11,'#2f7f9f','#1d4f74')); add('strokeW',stroke(560,120,13,'#fff6e0','#f0dfba'))
# 圓圈筆觸
def ring(w,seed,c1,c2):
    m=np.zeros((w,w),'f4'); y,x=np.mgrid[0:w,0:w].astype('f4'); c=w/2; r=np.hypot(x-c,y-c); a=(np.arctan2(y-c,x-c)/np.pi+1)/2; wd=w*(.035+.022*np.sin(a*6.28+1)); R=w*.42; n=noise(w,w,7,seed)*1.4; m=np.clip((wd-np.abs(r-R+n))*.7,0,1); return (np.clip(np.dstack([fill(w,w,c1,c2,seed),m]),0,1)*255+.5).astype('u1')
add('ring',ring(220,4,'#fff3c4','#ffd23a'))
# 汗、怒、煙、閃光、音符、心
def dropm(d,k): d.ellipse((16*k,34*k,64*k,86*k),fill=255); d.polygon([(40*k,4*k),(18*k,52*k),(62*k,52*k)],fill=255)
add('sweat',P(mask(80,96,dropm),'#d8f4ff','#6cc3ec',4,seed=2,hi=('#ffffff',mask(80,96,lambda d,k:d.ellipse((26*k,48*k,38*k,68*k),fill=230)))))
def ang(d,k):
    for q in range(4):
        a=q*1.5708+.4; p=[(60+np.cos(a+t)*r,60+np.sin(a+t)*r) for t,r in((.0,12),(.18,34),(.10,52),(.36,52),(.52,30),(.42,14))]; d.polygon([(x*k,y*k) for x,y in p],fill=255)
add('anger',P(mask(120,120,ang),'#ff4a35','#c4141c',4,outer=3,seed=4))
def puff(d,k):
    for x,y,r in((60,70,34),(92,54,30),(126,70,34),(92,88,32),(40,84,20),(146,88,20)): d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=255)
add('puff',P(mask(180,130,puff),'#fffaf0','#d8c8c4',4,seed=6))
add('spark',P(mask(120,120,lambda d,k:d.polygon([(x*k,y*k) for x,y in [(60,4),(68,50),(116,60),(68,70),(60,116),(52,70),(4,60),(52,50)]],fill=255)),'#fffdf0','#ffe27a',3,'#c97a12',seed=2,wo=.6))
add('note',P(mask(90,110,lambda d,k:(d.ellipse((10*k,70*k,44*k,98*k),fill=255),d.rectangle((36*k,14*k,44*k,86*k),fill=255),d.polygon([(40*k,12*k),(80*k,30*k),(78*k,50*k),(42*k,34*k)],fill=255))),'#ffd23a','#f08a1c',4,seed=3))
# 印章「帳」
def seal(t,c1='#d8261f',c2='#a5101a',W=150,sz=88):
    m=mask(W,W,lambda d,k:d.ellipse((10*k,10*k,(W-10)*k,(W-10)*k),fill=255)); a=P(m,c1,c2,5,outer=4,seed=5); lay=Image.new('L',(W,W),0); text(ImageDraw.Draw(lay),(W//2,W//2-2),t,'reg',sz,255); t_=wob(np.asarray(lay).astype('f4')/255,1.,10,3); rr=mask(W,W,lambda d,k:d.ellipse((18*k,18*k,(W-18)*k,(W-18)*k),outline=255,width=4*k)); t_=np.maximum(t_,rr); T=(np.dstack([fill(W,W,'#fff6dc','#ffe3a8',4),t_])*255).astype('u1'); return over(a,T)
add('seal',seal('帳')); 
# 皮夾：後片、鈔票、前片
def rr(x0,y0,x1,y1,r): return lambda d,k:d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,fill=255)
W,H=230,210; back=P(mask(W,H,rr(14,78,216,192,18)),'#7a2f1c','#4f1a14',5,seed=3); add('walB',back)
for i in range(6):
    m=mask(W,H,lambda d,k:d.polygon([((x+4)*k,(y)*k) for x,y in [(40+i*4,150),(34+i*22-12,34-(i%2)*8),(34+i*22+40,22+(i%3)*7),(120+i*12,150)]],fill=255)); add('walN%d'%i,P(m,'#7fb0ee' if i%2 else '#f08a72','#3f6fc4' if i%2 else '#c8402f',4,seed=9+i,hi=('#fff6e0',mask(W,H,lambda d,k:d.ellipse(((34+i*22)*k,(48)*k,(34+i*22+24)*k,(72)*k),fill=170)))))
f=P(mask(W,H,rr(10,104,220,200,20)),'#b5552c','#7a2f1a',5,outer=4,seed=6); st=mask(W,H,lambda d,k:[d.line([((22+j*12)*k,115*k),((29+j*12)*k,115*k)],fill=255,width=2*k) for j in range(16)]); f=over(f,(np.dstack([np.zeros((H,W,3),'f4')+hexf('#f2c88a'),st*.9])*255).astype('u1')); f=over(f,P(mask(W,H,lambda d,k:d.ellipse((96*k,132*k,134*k,170*k),fill=255)),'#ffe07a','#d99a24',4,seed=2)); add('walF',f)
# 燈泡（回合）
add('lampOn',P(mask(70,84,lambda d,k:(d.ellipse((12*k,8*k,58*k,56*k),fill=255),d.rounded_rectangle((24*k,50*k,46*k,74*k),4*k,fill=255))),'#fff3b0','#ffb52e',4,outer=3,oc='#ffd86a',seed=2)); add('lampOff',P(mask(70,84,lambda d,k:(d.ellipse((12*k,8*k,58*k,56*k),fill=255),d.rounded_rectangle((24*k,50*k,46*k,74*k),4*k,fill=255))),'#8a7f86','#4f444f',4,outer=3,oc='#3a2a30',seed=3))
# 帳單長條
def bill(w,h):
    c=fill(w,h,'#fffaf0','#f1e4c8',3,0.,.4); m=mask(w,h,lambda d,k:d.polygon([(0,8*k)]+[((i*10+5*(j%2)+0)*k,(2+7*(j%2))*k) for i in range(w//10+1) for j in(0,1)]+[(w*k,8*k),(w*k,(h-8)*k)]+[((w-i*10-5*(j%2))*k,(h-2-7*(j%2))*k) for i in range(w//10+1) for j in(0,1)]+[(0,(h-8)*k)],fill=255)); return (np.clip(np.dstack([c,m]),0,1)*255+.5).astype('u1')
add('bill',bill(700,84))
# 印章字
def stampt(t,w,h,sz,c='#d0201c',rot=-10):
    lay=Image.new('L',(w,h),0); d=ImageDraw.Draw(lay); d.rounded_rectangle((16,16,w-16,h-16),14,outline=255,width=9); text(d,(w//2,h//2),t,'reg',sz,255); lay=lay.rotate(rot,Image.BICUBIC); a=np.asarray(lay).astype('f4')/255; b=paint.brush_noise(w,h,5,10,4,w*h//30,None); a=wob(a,1.2,9,4)*np.clip((b-.24)*5+.25,.18,1); return (np.dstack([np.zeros((h,w,3),'f4')+hexf(c),a*.94])*255).astype('u1')
add('stPaid',stampt('已付清',330,170,92)); add('stLose',stampt('被付走',330,170,92,'#2f5f9f',8)); add('stS',stampt('滿座',230,150,84,'#d0201c',-8))
# ---- 打包 ----
def pack(items,W=2048,pad=3):
    it=sorted(items.items(),key=lambda q:-q[1].shape[0]); x=y=rh=0; pos={}
    for n,im in it:
        h,w=im.shape[:2]
        if x+w+pad>W: x=0; y+=rh+pad; rh=0
        pos[n]=(x,y,w,h); x+=w+pad; rh=max(rh,h)
    S_=np.zeros((y+rh,W,4),'u1')
    for n,im in it: x,y,w,h=pos[n]; S_[y:y+h,x:x+w]=im
    return S_,pos
if __name__=='__main__':
    s,pos=pack(SP); Image.fromarray(s).save('/home/claude/w/dist/a/fx.webp',quality=90,method=6,exact=False); json.dump(pos,open('/home/claude/w/src/fx.json','w')); print(s.shape,len(pos)); import os; print(os.path.getsize('/home/claude/w/dist/a/fx.webp')//1024,'KB'); bg=np.zeros(s.shape[:2]+(3,),'u1')+np.array([120,150,120],'u1'); a=s[...,3:]/255.; Image.fromarray((s[...,:3]*a+bg*(1-a)).astype('u1')).save('/home/claude/w/t/fx.jpg',quality=88)

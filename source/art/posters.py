# 手繪電影看板：九攤＋尾聲
from uiart import *
SH='/home/claude/w/art/out/shot/'; W,H=864,1216
def F(c): return hexf(c)
def grad(c1,c2,seed=1,am=.35): return fill(W,H,c1,c2,seed,am=am)
def rays(im,cx,cy,n,c,a=1.,ph=0,wd=.5,r0=0,seed=2):
    y,x=np.mgrid[0:H,0:W].astype('f4'); t=np.arctan2(y-cy,x-cx)+noise(W,H,90,seed)*.012; r=np.hypot(x-cx,y-cy); s=(t/(2*np.pi)*n+ph)%1; m=np.clip((wd/2-np.abs(s-.5))*r*2*np.pi/n/2.5,0,1)*np.clip((r-r0)/40,0,1)*a; return im*(1-m[...,None])+F(c)*m[...,None]
def blob_(im,m,c,c2=None,seed=3): m=np.clip(m,0,1)[...,None]; return im*(1-m)+(fill(W,H,c,c2 or c,seed))*m
def disc_(im,cx,cy,r,c,c2=None,soft=2.,seed=3): y,x=np.mgrid[0:H,0:W].astype('f4'); return blob_(im,np.clip((r-np.hypot(x-cx,y-cy)+noise(W,H,30,seed)*2)/soft,0,1),c,c2,seed)
def poly_(im,pts,c,c2=None,seed=4,wo=2.5): return blob_(im,wob(mask(W,H,lambda d,k:d.polygon([(x*k,y*k) for x,y in pts],fill=255),2),wo,22,seed),c,c2,seed)
def flames(im,base,h,n,cs,seed=5):
    r=np.random.default_rng(seed)
    for j,(c,c2,s) in enumerate(cs):
        for i in range(n):
            x=(i+.5+r.uniform(-.4,.4))*W/n; ht=h*s*r.uniform(.6,1.15); w=W/n*r.uniform(1.1,1.7); y0=base; Q=[(x-w/2,y0),(x-w*.42,y0-ht*.35),(x-w*.12,y0-ht*.62),(x+w*r.uniform(-.25,.25),y0-ht),(x+w*.18,y0-ht*.58),(x+w*.46,y0-ht*.30),(x+w/2,y0)]; im=poly_(im,Q,c,c2,seed+j*17+i,5)
    return im
def char(im,n,s=1.,dx=0,dy=0,flip=False,glow=None,sh=True,tint=None):
    a=np.asarray(Image.open(SH+n+'.png').convert('RGBA')).astype('f4')/255; 
    if flip: a=a[:,::-1]
    M=np.float32([[s,0,(1-s)*W/2+dx],[0,s,(1-s)*H/2+dy]]); pm=a.copy(); pm[...,:3]*=pm[...,3:]; b=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderValue=(0,0,0,0)); al=np.clip(b[...,3:],0,1); c=b[...,:3]/np.maximum(al,1e-3)
    if glow: g=cv2.GaussianBlur(al[...,0],(0,0),26); im=im*(1-g[...,None]*.85)+F(glow)*g[...,None]*.85
    if sh: g=cv2.GaussianBlur(np.roll(al[...,0],(14,-16),(0,1)),(0,0),9)[...,None]*.42; im=im*(1-g)+F('#1a0812')*g
    if tint is not None: c=tint(c)
    return im*(1-al)+np.clip(c,0,1)*al
def oilf(im,R=4): return paint.kuwahara((np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),R,60,2.2)[...,::-1].astype('f4')/255
def title(im,lines,cs=('#ffe04a','#ff9b1c'),ink='#5a0a10',oc='#fff4d8',depth=12,skew=-.06,seed=5,dc=None):
    """lines: (字,x,y,大小,直排)"""
    lay=Image.new('L',(W,H),0); d=ImageDraw.Draw(lay)
    for t,x,y,s,v in lines: text(d,(x,y),t,'reg',s,255,vert=v,gap=.98,stroke=max(1,int(s*.012)),sf=255)
    a=np.asarray(lay).astype('f4')/255; M=np.float32([[1,skew,-skew*H/2],[skew*.55,1,-skew*.55*W/2]]); a=cv2.warpAffine(a,M,(W,H)); a=wob(a,1.4,18,seed)
    def gr(m,r): return cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))),(0,0),1.)
    ex=np.zeros_like(a); 
    for i in range(depth): ex=np.maximum(ex,np.roll(a,(i+1,i//2),(0,1)))
    body=np.maximum(a,ex); o1=gr(body,7); o2=gr(o1,8); im=im*(1-o2[...,None])+F(oc)*o2[...,None]; im=im*(1-o1[...,None])+F(ink)*o1[...,None]; dcol=F(dc or '#b3161a'); im=im*(1-ex[...,None])+fill(W,H,dc or '#c81e1e','#7a0c14',7)*ex[...,None]
    ys=np.where(a.max(1)>.5)[0]; y0,y1=ys.min(),ys.max(); g=np.clip((np.arange(H,dtype='f4')-y0)/max(1,y1-y0),0,1)[:,None]; b=paint.brush_noise(W,H,seed,30,6,5000,.1); t=np.clip(g+(b-.5)*.7,0,1)[...,None]; col=F(cs[0])*(1-t)+F(cs[1])*t; im=im*(1-a[...,None])+col*a[...,None]; hi=np.clip(a-np.roll(a,(5,4),(0,1)),0,1)*.8; return im*(1-hi[...,None])+hi[...,None]
def small_(im,t,x,y,s,c='#fff4d8',ink='#2a0c12',st=4,f='reg',ang=0,vert=False,bg=None):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    if bg: 
        w=len(t)*s*1.02; q=SP[bg]; q=Image.fromarray(q).resize((int(w*1.32+60),int(s*1.9))); lay.paste(q,(int(x-w*.60-24),int(y-s*.95)),q)
    text(d,(x,y),t,f,s,rgb(c)+(255,),stroke=st,sf=rgb(ink)+(255,),vert=vert); 
    if ang: lay=lay.rotate(ang,Image.BICUBIC,center=(x,y))
    a=np.asarray(lay).astype('f4')/255; return im*(1-a[...,3:])+a[...,:3]*a[...,3:]
def board(im,seed=1):
    b=paint.brush_noise(W,H,seed+30,34,7,3200,.7)[...,None]; im=im*(1+(b-.5)*.16); n=noise(W,H,3,seed)*.012; im=im+n[...,None]
    y,x=np.mgrid[0:H,0:W].astype('f4'); e=np.minimum(np.minimum(x,W-1-x),np.minimum(y,H-1-y))+noise(W,H,16,seed)*4; m=np.clip((e-9)/3,0,1)[...,None]; im=im*m+F('#f4e6c4')*(1-m); m=np.clip((e-22)/2,0,1)*np.clip((30-e)/2,0,1); im=im*(1-m[...,None]*.85)+F('#f4e6c4')*m[...,None]*.85
    r=np.random.default_rng(seed)
    for i in range(4): x0=r.uniform(0,W); im[:, int(x0):int(x0)+1]*=.9
    return np.clip(im,0,1)
def save(n,im,q=84):
    a=(np.clip(im,0,1)*255+.5).astype('u1'); o=Image.fromarray(a).resize((540,760),Image.LANCZOS); o.save('/home/claude/w/dist/a/po_%s.webp'%n,quality=q,method=6); Image.fromarray(a).save(SH+'full_%s.png'%n)
D={}
def P_(f): D[f.__name__]=f; return f
@P_
def ade():
    im=grad('#f7b52e','#e8641c',1); im=rays(im,430,430,18,'#ffe07a',.75,0,.5); im=disc_(im,430,400,330,'#fff0b8','#ffd25a',3); im=char(im,'p_ade',1.10,10,40); im=oilf(im)
    im=title(im,[('嘴上',235,860,212,0),('說說',610,1050,212,0)]); im=small_(im,'他說，他有要付。',430,96,56,ang=2,bg='strokeR'); return im
@P_
def qi():
    im=grad('#38c4d4','#ff7fb4',2); 
    for r in(560,440,330,230): im=disc_(im,560,470,r,'#ffd3e4' if r in(560,330) else '#5fd6e2',None,3,r)
    im=char(im,'p_qi',1.08,-30,70); im=oilf(im); im=title(im,[('嗶',232,1030,340,0)],cs=('#ffffff','#bff4fa'),ink='#0f3f5c',dc='#1f9fb8',skew=-.10); im=small_(im,'快到，你錢包還沒掏。',455,96,52,ang=-2,bg='strokeB'); return im
@P_
def yi():
    im=grad('#c4222a','#7a0e1a',3); 
    for i in range(9): im=poly_(im,[(i*100-20,0),(i*100+40,0),(i*100+30,H),(i*100-30,H)],'#a81620','#5a0a14',30+i,6)
    im=poly_(im,[(470,110),(740,110),(740,60),(850,165),(740,270),(740,220),(470,220)],'#2fa06a','#1f7a50',8); im=small_(im,'洗手間',610,166,66,st=0); im=char(im,'p_yi',1.12,-10,60); im=oilf(im); im=title(im,[('我去一下',430,880,172,0),('洗手間',480,1060,195,0)],cs=('#fff07a','#ffb02e')); im=small_(im,'她會回來。帳單不會。',300,300,44,ang=90 if 0 else -4,bg='strokeK') if 0 else small_(im,'帳單也去了',150,470,50,vert=True); return im
@P_
def jiu():
    im=grad('#12345a','#1f7f8f',4); im=disc_(im,640,230,170,'#fff2c0','#ffd77a',3)
    for j,(y,c,c2) in enumerate(((640,'#2fa0b0','#1f7080'),(760,'#49b8c4','#27808f'),(880,'#e9f7f2','#6fc4cc'))): im=poly_(im,[(0,H)]+[(x,y+60*np.sin(x/95+j*1.7)+26*np.sin(x/37+j)) for x in range(0,W+30,30)]+[(W,H)],c,c2,12+j,5)
    e=np.asarray(Image.open(SH+'p_jiu.png').convert('RGBA')); 
    r=np.random.default_rng(4)
    for i in range(9): x,y,a=r.uniform(30,W-30),r.uniform(40,620),r.uniform(-.6,.6); q=[(-34,-52),(34,-52),(34,52),(-34,52)]; R=lambda p:(x+p[0]*np.cos(a)-p[1]*np.sin(a),y+p[0]*np.sin(a)+p[1]*np.cos(a)); im=poly_(im,[R(p) for p in q],'#e0281f','#a81418',40+i,1.5); im=disc_(im,x,y,17,'#ffd23f',None,2,i)
    im=char(im,'p_jiu',1.10,0,60); im=oilf(im); im=title(im,[('收好',235,860,212,0),('收好',620,1050,212,0)]); im=small_(im,'你有幾個口袋？',430,96,58,ang=-2,bg='strokeR'); return im
@P_
def lin():
    im=np.zeros((H,W,3),'f4')+F('#efe8de'); im=im*(fill(W,H,'#ffffff','#e0d6cc',5)); m=mask(W,H,lambda d,k:d.polygon([(430*k,0),(W*k,0),(W*k,H*k),(330*k,H*k)],fill=255),1); im=blob_(im,wob(m,3,26,3),'#14101a','#2a1a2a',6)
    im=char(im,'p_lin',1.12,0,50); 
    im=oilf(im); g=(im@np.array([.3,.59,.11],'f4'))[...,None]; red=np.clip((im[...,0]-np.maximum(im[...,1],im[...,2])-.36)*8,0,1)[...,None]; bw=np.clip((g-.12)*1.35,0,1)*np.array([1.,.985,.96],'f4'); im=bw*(1-red)+im*red*1.05
    im=title(im,[('一人',210,900,250,0),('一半',650,1010,250,0)],cs=('#ff4a3a','#b8101c'),ink='#14060a',dc='#3a0a10'); im=small_(im,'感情可以不談。帳一定要算。',440,92,44,c='#ffffff',ang=0,bg='strokeR'); return im
@P_
def hao():
    im=grad('#5a0e16','#c4281c',6); im=rays(im,430,420,22,'#ffb52e',.55,.2,.42); im=flames(im,H,620,7,[('#e8471c','#b8201a',1.),('#ff8a1f','#e8501c',.78),('#ffcf4a','#ff961f',.52)],5); im=char(im,'p_hao',1.14,-6,70,glow='#ffb23a'); im=oilf(im); im=title(im,[('整間',235,850,212,0),('我包了',530,1050,205,0)],cs=('#fff4a8','#ffb21f'),dc='#8a0f14'); im=small_(im,'三十桌。一個男人。',430,92,54,ang=2,bg='strokeK'); return im
@P_
def bo():
    im=grad('#e9e2d2','#b8b0a0',7); im=disc_(im,430,330,320,'#c81f1c','#8f1216',4)
    for i in range(7): x=[40,120,205,690,760,830,20][i]; im=poly_(im,[(x-11,0),(x+11,0),(x+15,H),(x-13,H)],'#1f2a28','#0f1614',20+i,3); [setattr(np,'_',0) for _ in ()]
    im=char(im,'p_bo',1.10,0,-330); im=oilf(im); g=(im@np.array([.3,.59,.11],'f4'))[...,None]; im=im*.62+g*.38
    im=poly_(im,[(0,820),(W,760),(W,H),(0,H)],'#120c10','#241820',9,7); im=title(im,[('伯父',235,880,195,0),('不說話',545,1055,195,0)],cs=('#ffffff','#d8d0c4'),ink='#000000',oc='#c81f1c',dc='#5a4a48'); im=small_(im,'全片，無對白。',430,90,54,ang=0,bg='strokeK'); return im
@P_
def ma():
    im=grad('#ff9f9a','#e8342e',8); im=rays(im,430,430,26,'#ffe7a8',.8,0,.5); im=disc_(im,430,410,330,'#fff6d8','#ffd884',3)
    r=np.random.default_rng(6)
    for i in range(12):
        a=i*np.pi/6; x,y=430+np.cos(a)*345,420+np.sin(a)*345
        for k in range(6): b=k*np.pi/3+i; im=disc_(im,x+np.cos(b)*30,y+np.sin(b)*30,27,'#ff7fa4' if i%2 else '#fff0ea','#e03a6a' if i%2 else '#ffb8c8',2,i*7+k)
        im=disc_(im,x,y,17,'#ffd23f',None,2,i)
    im=char(im,'p_ma',1.16,0,60); im=oilf(im); im=title(im,[('阿嬤',235,860,220,0),('有錢',620,1050,220,0)],cs=('#fff6a8','#ffbe2e')); im=small_(im,'八十二年，沒人請過她。',440,92,48,ang=0,bg='strokeR'); return im
@P_
def nv():
    im=grad('#16243f','#5a1a22',9); im=disc_(im,640,220,120,'#f7f0d0','#d8dcc8',3); im=flames(im,H-60,760,6,[('#e8471c','#a81c18',1.),('#ff8a1f','#e8501c',.80),('#ffdc6a','#ff9a1f',.55)],8); im=char(im,'p_nv',1.12,0,70,glow='#ff9a2e'); im=oilf(im); im=title(im,[('今天',225,860,205,0),('老闆請',545,1050,200,0)]); im=small_(im,'最後一攤。她不收錢。',430,92,52,ang=-2,bg='strokeK'); return im
@P_
def small():
    im=grad('#8fd4ee','#fff0c0',10); im=rays(im,430,760,24,'#ffffff',.6,0,.45); im=disc_(im,430,760,330,'#ffd77a','#ff9f4a',4); im=char(im,'p_small',1.12,0,70); im=oilf(im); im=title(im,[('二十年後',430,975,205,0)],cs=('#ffffff','#ffe9a0'),ink='#1f4a6a',dc='#2f86a8'); im=small_(im,'換你了。',430,1125,64,ang=0,bg='strokeR'); return im
if __name__=='__main__':
    N=sys.argv[1].split(',') if len(sys.argv)>1 else list(D)
    for n in N: save(n,board(D[n](),len(n)*7+3)); print(n,os.path.getsize('/home/claude/w/dist/a/po_%s.webp'%n)//1024,'KB',flush=True)
    F_=[Image.open('/home/claude/w/dist/a/po_%s.webp'%n) for n in D if os.path.exists('/home/claude/w/dist/a/po_%s.webp'%n)]; o=Image.new('RGB',(378*5,532*2),(40,30,30))
    for i,f in enumerate(F_): o.paste(f.resize((370,520),Image.LANCZOS),((i%5)*378+4,(i//5)*532+6))
    o.save('/home/claude/w/t/p2.jpg',quality=90)

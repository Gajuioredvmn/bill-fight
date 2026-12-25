from uiart import *
OUTD='/home/claude/w/dist/a/'
def sv(n,a,q=86): Image.fromarray(a).save(OUTD+n+'.webp',quality=q,method=6); print(n,a.shape,os.path.getsize(OUTD+n+'.webp')//1024,'KB',flush=True)
def wood(w,h,c1,c2,seed,holes=True,round_=16):
    m=mask(w,h,lambda d,k:d.rounded_rectangle((12*k,12*k,(w-12)*k,(h-14)*k),round_*k,fill=255),2); a=P(m,c1,c2,6,outer=0,seed=seed,wo=2.4); f=a.astype('f4')/255; g=cv2.resize(np.random.default_rng(seed).normal(0,1,(h//3,6)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC); f[...,:3]*=1+np.clip(g,-1.5,1.5)[...,None]*.05
    y=np.linspace(0,1,h)[:,None]; inn=wob(mask(w,h,lambda d,k:d.rounded_rectangle((22*k,21*k,(w-22)*k,(h-25)*k),10*k,outline=255,width=3*k),2),1.2,12,seed); f[...,:3]=f[...,:3]*(1-inn[...,None]*.55)+hexf('#ffe2a0')*inn[...,None]*.55
    if holes:
        for x in(36,w-36): b=mask(w,h,lambda d,k:d.ellipse(((x-7)*k,(h/2-8)*k,(x+7)*k,(h/2+6)*k),fill=255),2); f[...,:3]=f[...,:3]*(1-b[...,None])+hexf('#f2c23a')*b[...,None]
    return (np.clip(f,0,1)*255+.5).astype('u1')
sv('u_b1',wood(640,132,'#d8341f','#9c1418',3)); sv('u_b2',wood(640,132,'#2f8f8a','#17565c',4)); sv('u_b3',wood(640,132,'#8a5a2c','#54321a',5)); sv('u_b4',wood(640,132,'#e9a62c','#b56a14',6))
# 牛皮紙
w=h=420; a=fill(w,h,'#c99a62','#a87a48',7,None,.35); n=noise(w,h,40,3)*.05+noise(w,h,3,4)*.03; a=a*(1+n[...,None]); [cv2.line(a,(int(x),0),(int(x+np.sin(x)*30),h),(.62,.44,.26),1,cv2.LINE_AA) for x in(70,150,262,350)]; sv('u_kraft',np.dstack([(np.clip(a,0,1)*255).astype('u1'),np.full((h,w),255,'u1')]),78)
# 戲院外牆：深紅磁磚＋髒痕
w,h=720,1280; t=tiles(w,h,12,40,'#7a1a20','#5e1218','#3a0a10',5,.10)[...,::-1].astype('f4')/255; b=paint.brush_noise(w,h,4,40,9,3000,1.4)[...,None]; t=t*(1+(b-.5)*.35); y=np.linspace(0,1,h)[:,None,None]; t=t*(1.12-.55*y); sv('u_wall',np.dstack([(np.clip(t,0,1)*255).astype('u1'),np.full((h,w),255,'u1')]),74)
# 戲院招牌
w,h=1080,250; m=mask(w,h,lambda d,k:d.polygon([(20*k,40*k),((w-20)*k,40*k),((w-60)*k,(h-24)*k),(60*k,(h-24)*k)],fill=255),2); a=P(m,'#e8b63a','#c07a18',7,outer=0,seed=8); m2=mask(w,h,lambda d,k:d.polygon([(66*k,64*k),((w-66)*k,64*k),((w-94)*k,(h-48)*k),(94*k,(h-48)*k)],fill=255),2); a=over(a,P(m2,'#b3161e','#780c16',4,seed=9)); lay=Image.new('L',(w,h),0); d=ImageDraw.Draw(lay)
for i,ch in enumerate('好客大戲院'): text(d,(230+i*155,122),ch,'reg',118,255)
s=np.asarray(lay).astype('f4')/255; s=wob(s,1.2,14,5); sh=np.roll(s,(7,4),(0,1)); a=over(a,(np.dstack([np.zeros((h,w,3))+hexf('#3a060c'),sh])*255).astype('u1')); a=over(a,(np.dstack([fill(w,h,'#fff3b8','#ffc02e',6),s])*255).astype('u1'))
sv('u_marq',a)
# 戲票
w,h=900,300; m=mask(w,h,lambda d,k:(d.rectangle((14*k,14*k,(w-14)*k,(h-14)*k),fill=255),[d.ellipse(((x-13)*k,(y-13)*k,(x+13)*k,(y+13)*k),fill=0) for x in(14,w-14) for y in range(28,h,34)],[d.ellipse(((640-15)*k,(y-15)*k,(640+15)*k,(y+15)*k),fill=0) for y in(14,h-14)]),2); a=P(m,'#ffe08a','#f2b84a',4,seed=11,wo=.8); f=a.astype('f4')/255; dash=mask(w,h,lambda d,k:[d.line([(640*k,(34+i*22)*k),(640*k,(46+i*22)*k)],fill=255,width=4*k) for i in range(11)],2); br=mask(w,h,lambda d,k:d.rectangle((36*k,32*k,612*k,(h-32)*k),outline=255,width=4*k),2); dash=np.maximum(dash,br); f[...,:3]=f[...,:3]*(1-dash[...,None]*.75)+hexf('#b3261c')*dash[...,None]*.75; sv('u_tick',(np.clip(f,0,1)*255).astype('u1'))
# 點菜單（續攤用）
w,h=700,960; a=np.zeros((h,w,4),'u1'); f=fill(w,h,'#fff6f2','#fbe6e2',12,0.,.25); a=np.dstack([(np.clip(f,0,1)*255).astype('u1'),(mask(w,h,lambda d,k:d.polygon([(6*k,8*k),((w-8)*k,6*k),((w-6)*k,(h-10)*k)]+[((w-6-i*17.2)*k,(h-(4 if i%2 else 16))*k) for i in range(41)]+[(6*k,(h-8)*k)],fill=255),2)*255).astype('u1')]); im=Image.fromarray(a); d=ImageDraw.Draw(im); R_=rgb('#d8524a'); d.rectangle((34,120,w-34,h-60),outline=R_,width=3); [d.line((34,y,w-34,y),fill=R_,width=2) for y in(190,420,650)]; sv('u_menu',np.asarray(im).copy(),84)

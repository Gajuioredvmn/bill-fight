import sys; sys.path.insert(0,'/home/claude/w/art')
from setkit import *
SETS={}
def st(n):
    def w(f): SETS[n]=f; return f
    return w
FL=-.74  # 地板（桌面是 0）
def strips(s,x,y,z,names,w=.085,h=.46,col='#d3281f',tc='#ffe9b0',gap=.115,pr=None,f='reg'):
    for i,n in enumerate(names):
        im=canvas(72,390,col,.12,i+2); D=ImageDraw.Draw(im); text(D,(36,150 if pr else 195),n,f,52 if len(n)<5 else 44,rgb(tc),vert=True,gap=1.04)
        if pr: text(D,(36,356),str(pr[i]),'pot',28,rgb('#ffffff'))
        s.quad((x+i*gap,y+((i*37)%5-2)*.006,z),(w/2,0,0),(0,h/2,0),arr(im),2,3,ink=.5,w=64)
def fan(s,c,r=.20,R=None):
    x,y,z=c; a=np.arange(33)/32*2*np.pi
    for rr in(r,r*.68,r*.36): s.wire(np.stack([x+rr*np.cos(a),y+rr*np.sin(a),np.full(33,z+.05-.02*(rr/r))],1),.006,'#e8e4d6',4,ink=.5)
    for k in range(10): b=k*np.pi/5; s.wire([(x,y,z+.07),(x+r*np.cos(b),y+r*np.sin(b),z+.03)],.004,'#e8e4d6',4,ink=.3)
    s.ball((x,y,z-.02),.05,'#3b6f8f',(1,1,1)); s.box((x,y-.05,z-.10),(.10,.16,.10),'#dfe6e0'); 
def crate(s,c,col='#c9a227',R=None):
    x,y,z=c; s.box((x,y+.15,z),(.40,.30,.30),u8(fabric(col,64,64,3,.2)),R=R)
    for dy in(.09,.20): s.box((x,y+dy,z+.151),(.30,.05,.004),'#5a4212',ink=.2,R=R)
def dish_food(s,c,r,kind,seed=1):
    """盤子上的菜"""
    x,y,z=c; g=np.random.default_rng(seed); s.plate(c,r)
    def pile(n,cols,size,sq=(1,.7,1),h=.35,rr=.62):
        for i in range(n): a=g.uniform(0,6.28); q=np.sqrt(g.random())*r*rr; s.ball((x+np.cos(a)*q,y+r*.12+(1-q/(r*rr))*r*h,z+np.sin(a)*q),r*size*g.uniform(.8,1.2),cols[i%len(cols)],sq,8,6,ink=.45,gloss=.25)
    if kind=='clam': pile(26,['#d9b98a','#8a5a34','#f2dcae','#5d3a26'],.17,(1,.55,.75)); pile(7,['#4c9a3f','#d8432b'],.09)
    if kind=='chicken': pile(20,['#7a3416','#a14d1e','#5d2410'],.2,(1,.8,.8),.5); pile(9,['#3f8f3a','#2c6f2a'],.12,(1,.2,.6),.7)
    if kind=='greens':
        for i in range(26): a=g.uniform(0,6.28); q=r*.5; p0=np.array([x+np.cos(a)*q*g.uniform(.1,1),y+r*.2,z+np.sin(a)*q*g.uniform(.1,1)]); b=a+g.normal(0,1.2); s.wire([p0,p0+[np.cos(b)*r*.25,r*.18,np.sin(b)*r*.25],p0+[np.cos(b)*r*.5,r*.02,np.sin(b)*r*.5]],r*.05,['#3f8f3a','#79b84a','#2c6f2a'][i%3],5,ink=.35)
    if kind=='shrimp':
        for i in range(11): 
            a=g.uniform(0,6.28); q=g.uniform(.1,.55)*r; cx,cz=x+np.cos(a)*q,z+np.sin(a)*q; b=g.uniform(0,6.28); t=np.linspace(0,3.8,9); s.wire(np.stack([cx+np.cos(t+b)*r*.17,np.full(9,y+r*.18+i%3*r*.09),cz+np.sin(t+b)*r*.17],1),r*.075,['#f0714a','#f7a07a'][i%2],6,ink=.45)
    if kind=='tofu': pile(14,['#f6e6c2','#efd49a'],.2,(1,.8,1)); pile(8,['#c43a22','#7a1f12'],.1); pile(6,['#4c9a3f'],.07)
    if kind=='fish':
        s.ball((x,y+r*.24,z),r*.62,'#d8794a',(1.15,.36,.46),16,9,gloss=.4); s.ball((x-r*.62,y+r*.26,z),r*.25,'#c25f34',(1,.7,.8)); s.add((np.array([[x+r*.6,y+r*.25,z],[x+r*1.0,y+r*.42,z-r*.22],[x+r*.92,y+r*.26,z],[x+r*1.0,y+r*.42,z+r*.22]]),np.array([(0,1,2),(0,2,3),(2,1,0),(3,2,0)]),np.zeros((4,2))),'#b24f28'); s.ball((x-r*.74,y+r*.34,z+r*.13),r*.05,'#ffffff',ink=0); s.ball((x-r*.755,y+r*.345,z+r*.165),r*.028,'#111111',ink=0)
        for i in range(9): a=g.uniform(0,6.28); s.wire([(x+g.uniform(-.4,.4)*r,y+r*.45,z+g.uniform(-.2,.2)*r),(x+g.uniform(-.4,.4)*r,y+r*.5,z+g.uniform(-.2,.2)*r)],r*.03,['#4c9a3f','#f2e2a8','#d8432b'][i%3],4,ink=.3)
def sticks(s,c,a=.3,L=.21,col='#8a4a22'):
    x,y,z=c
    for k in(-1,1): d=np.array([np.sin(a+k*.03),0,-np.cos(a+k*.03)]); p=np.array([x+k*.006,y+.006,z]); s.wire([p,p+d*L],.0042,col,5,ink=.4)
def chair(s,c,ang,col='#a81814',wood='#5a2418'):
    x,y,z=c; a=np.radians(ang); f=np.array([np.sin(a),0,np.cos(a)]); r=np.array([np.cos(a),0,-np.sin(a)]); p=np.array([x,y,z]); s.box(tuple(p+[0,.44,0]),(.38,.07,.36),col,R=(0,ang,0)); s.box(tuple(p-f*.17+[0,.74,0]),(.33,.34,.045),col,R=(0,ang,0)); s.box(tuple(p-f*.17+[0,.93,0]),(.37,.045,.055),wood,R=(0,ang,0))
    for sg in(-1,1): s.cyl(tuple(p-f*.17+r*sg*.17),tuple(p-f*.17+r*sg*.17+[0,.93,0]),.016,.016,wood,6); s.cyl(tuple(p+f*.15+r*sg*.16),tuple(p+f*.15+r*sg*.16+[0,.42,0]),.016,.016,wood,6)
# 主桌：圓角長桌，遠邊在 z=-.175（對面的人整個坐在桌邊後面），近邊在 .72（我的肚子前面）
TB=dict(cz=.2725,b=.4475,a=.70)
def warp(gs,n):
    for g in gs:
        P=g['P']; x,z=P[:,0]-0.,P[:,2]-TB['cz']; r=np.hypot(x,z); c,q=np.divide(x,r,out=np.zeros_like(r),where=r>1e-6),np.divide(z,r,out=np.ones_like(r),where=r>1e-6); R=(np.abs(c/TB['a'])**n+np.abs(q/TB['b'])**n)**(-1/n); P[:,0]=c*r*R; P[:,2]=TB['cz']+q*r*R
def base_table(s,cloth,skirt=.20,seg=72,n=4.):
    k=len(s.G); s.table((0,FL,TB['cz']),1.,.74,cloth,skirt=skirt,seg=seg); warp(s.G[k:k+2],n); g=s.G[k+1]; P=g['P']; g['U']=np.stack([.5+.5*P[:,0]/TB['a'],.5+.5*(P[:,2]-TB['cz'])/TB['b']],1)
def room(s,W,D,H,wall,floor,ceil='#3a2622',z0=1.6,side=None):
    s.quad((0,FL+H/2,-D),(W/2,0,0),(0,H/2,0),wall,24,14,ink=0); s.quad((0,FL,(z0-D)/2),(W/2,0,0),(0,0,-(z0+D)/2),floor,24,20,ink=0)
    sd=side if side is not None else wall
    for sx in(-1,1): s.quad((sx*W/2,FL+H/2,(z0-D)/2),(0,0,-(z0+D)/2*sx*-1*-1),(0,H/2,0),sd,14,12,ink=0)
    s.quad((0,FL+H,(z0-D)/2),(W/2,0,0),(0,0,(z0+D)/2),ceil,14,14,ink=0)
def register(s,c):
    x,y,z=c; s.box((x,y+.07,z),(.30,.14,.26),'#e6e0d0'); s.box((x,y+.20,z-.03),(.26,.12,.12),'#3a4148',R=(-18,0,0)); s.box((x,y+.20,z+.035),(.22,.08,.004),'#7fe0a0',glow=.7,ink=.2,R=(-18,0,0)); s.box((x,y+.045,z+.131),(.22,.03,.006),'#8a8478',ink=.3)
def cat(s,c,k=1.):
    x,y,z=c; g='#f3c23a'; s.ball((x,y+.07*k,z),.07*k,g,(1,1.05,.9)); s.ball((x,y+.165*k,z),.055*k,g,(1.1,.95,1)); 
    for sx in(-1,1): s.cyl((x+sx*.032*k,y+.20*k,z),(x+sx*.042*k,y+.245*k,z),.02*k,.002*k,g,6)
    s.wire([(x+.05*k,y+.10*k,z+.02),(x+.085*k,y+.17*k,z+.03),(x+.075*k,y+.225*k,z+.03)],.02*k,g,6); s.ball((x,y+.12*k,z+.04*k),.05*k,'#c8261f',(1,.25,.7)); 
    for sx in(-1,1): s.ball((x+sx*.02*k,y+.172*k,z+.052*k),.006*k,'#1a0f0c',ink=0)
def calendar(s,c,d='24'):
    im=canvas(160,220,'#fbf6ea',.05); D=ImageDraw.Draw(im); D.rectangle((0,0,160,44),fill=rgb('#c8261f')); text(D,(80,22),'十二月','hun',26,rgb('#ffffff')); text(D,(80,120),d,'dela',92,rgb('#c8261f')); text(D,(80,194),'宜 請客','kai',28,rgb('#2a1a18')); s.quad(c,(.10,0,0),(0,.14,0),arr(im),1,1,ink=.7,w=110)
@st('s1')
def s1(closed=False,name='s1'):
    s=Set(name); W,D,H=6.4,3.5,2.9
    wall=np.vstack([u8(fabric('#e0903c',1024,250,3,.20,'#c96a2a')),tiles(1024,214,34,7,'#f1e7cf','#e2d3b0','#b9a98a',2)]); floor=tiles(768,768,16,14,'#8c4a34','#7a3c2a','#4a2a22',3,.10); room(s,W,D,H,wall,floor,'#4a2f28')
    # 招牌橫幅
    im=canvas(900,170,'#b51d1a',.12,4); d=ImageDraw.Draw(im); text(d,(450,86),'好 客 熱 炒','reg',128,rgb('#ffd45a'),7,rgb('#5a0d0d')); s.quad((0,1.30,-D+.05),(1.25,0,0),(0,.235,0),arr(im),8,3,glow=0 if closed else .35,w=760)
    strips(s,-1.02,.72,-D+.03,['三杯雞','炒水蓮','鹽酥蝦','鳳梨蝦球','宮保皮蛋'],pr=[180,120,220,250,150]); strips(s,.36,.72,-D+.03,['炒海瓜子','蒜泥白肉','蔥爆牛肉','炸豆腐'],pr=[200,180,220,90])
    calendar(s,(-.14,.62,-D+.03)); fan(s,(-1.35,1.02,-D+.18)); 
    # 冰箱
    s.box((-1.55,FL+.90,-3.05),(.72,1.80,.62),'#d9dcd2'); g=canvas(200,420,'#bfe6ee',.1); dd=ImageDraw.Draw(g)
    for j in range(5):
        for i in range(7): c=[('#2f7a3c','#f2e2b8'),('#8a4a1c','#f7d36a'),('#d8432b','#ffffff')][(j+i//3)%3]; x=14+i*26; y=18+j*82; dd.rounded_rectangle((x,y+18,x+18,y+66),5,fill=rgb(c[0])); dd.rectangle((x+5,y,x+13,y+20),fill=rgb(c[0])); dd.rectangle((x,y+34,x+18,y+50),fill=rgb(c[1]))
        dd.line((0,y+72,200,y+72),fill=rgb('#6f7f84'),width=5)
    s.quad((-1.55,FL+.98,-2.735),(.31,0,0),(0,.70,0),arr(g),3,6,glow=.12 if closed else .55,w=200)
    # 櫃台
    s.box((1.35,FL+.52,-2.75),(1.35,1.04,.50),planks(256,160,9,'#8a4526',3)); s.box((1.35,FL+1.06,-2.75),(1.45,.05,.58),'#c98348'); register(s,(1.12,FL+1.085,-2.72)); cat(s,(1.58,FL+1.085,-2.66),1.15)
    im=canvas(200,90,'#f4e4bc',.08); d=ImageDraw.Draw(im); text(d,(100,45),'櫃台','reg',62,rgb('#b3201c')); s.quad((1.35,FL+.62,-2.495),(.24,0,0),(0,.11,0),arr(im),1,1,w=130)
    # 廚房出菜口：火光
    s.box((-.62,FL+1.42,-3.42),(.98,.60,.10),'#3a2420'); im=canvas(220,130,'#ff9a2e' if not closed else '#2a2430',.3,6,'#ffd86a' if not closed else None); s.quad((-.62,FL+1.42,-3.365),(.42,0,0),(0,.24,0),arr(im),3,2,glow=.9 if not closed else 0,w=120,ink=.4)
    # 啤酒箱
    for i in range(3): crate(s,(2.35,FL+i*.31,-2.95),['#c9a227','#b8332a','#2f6f9a'][i])
    crate(s,(-2.3,FL,-2.9)); crate(s,(-2.3,FL+.31,-2.9),'#2f8f5a')
    if not closed:
        for (x,y,z,t) in((-.78,1.02,-1.9,'客'),(.80,1.06,-2.0,'炒'),(-1.7,1.05,-1.6,None),(1.75,1.0,-1.5,None)) : s.lantern((x,y,z),.15,t)
        s.light((-.8,.95,-1.7),'#ff9a4a',1.0,.9,False).light((.8,.98,-1.8),'#ff9a4a',1.0,.9,False).light((0,1.9,.1),'#ffe2b0',2.3,1.6).light((-1.3,1.8,-2.2),'#ffd9a0',1.6,1.4).light((1.4,1.8,-2.0),'#ffd9a0',1.6,1.4).light((-.62,FL+1.4,-3.1),'#ff8a2a',1.2,.6,False).light((-1.55,.3,-2.5),'#a8e8ff',.6,.6,False)
    else: 
        s.amb=np.array([.20,.24,.40]); s.light((0,1.5,-.2),'#ffd08a',2.2,1.1).light((1.6,1.6,-3.0),'#7fa8ff',.5,1.2).light((-1.55,.3,-2.4),'#8fd0ff',.8,.8,False)
        s.wire([(0,2.1,-.55),(0,1.02,-.55)],.007,'#1a1214',4); s.cyl((0,1.02,-.55),(0,.94,-.55),.02,.025,'#3a3030',8); s.ball((0,.90,-.55),.045,'#fff0b8',glow=1.,noao=True); 
    # 旁邊桌子
    for (x,z,cl) in((-1.05,-1.75,'#c8242a'),(1.12,-1.62,'#c8242a')):
        s.table((x,FL,z),.42,.72,cl,seg=22)
        if not closed: dish_food(s,(x-.1,FL+.725,z+.1),.10,'clam',3); dish_food(s,(x+.14,FL+.725,z-.05),.09,'greens',4); s.bottle((x-.02,FL+.725,z-.2)); s.bottle((x+.09,FL+.725,z-.24),'#8a4a1c')
        for k in range(3):
            a=k*2.1+.6; q=(x+np.cos(a)*.62,z+np.sin(a)*.5)
            if closed: 
                if k<2: s.stool((x+(k-.5)*.34,FL+.735,z),h=.40)
            else: s.stool((q[0],FL,q[1]))
    if closed:  # 半拉的鐵門在側邊、椅子疊起來
        for i in range(5): s.stool((2.2,FL+i*.10,-1.6),h=.46)
    # 主桌
    t=u8(np.clip(cv2.resize(tiles(512,512,2,2,'#1f7f63','#1f7f63','#1b6f57',5,.02).astype('f4')/255,(512,512))*(.92+.16*paint.brush_noise(512,512,4,70,9,1500)[...,None]),0,1)); base_table(s,t)
    if not closed:
        dish_food(s,(-.27,0,.135),.088,'clam',5); dish_food(s,(.28,0,.125),.09,'chicken',6); dish_food(s,(-.46,0,-.01),.10,'shrimp',7); dish_food(s,(.48,0,-.01),.10,'greens',8)
        s.bottle((-.305,0,.005)); s.bottle((.315,0,-.005),'#8a4a1c'); s.glass((-.345,0,.255)); s.glass((.36,0,.24)); s.bowl((.45,0,.20),.055); s.bowl((-.42,0,.30),.05); sticks(s,(-.33,0,.42),.12); sticks(s,(.34,0,.45),-.1)
    else:
        s.bowl((-.46,0,.20),.055); s.box((.48,.012,.12),(.16,.02,.10),'#e8e2d2',R=(0,20,0)); s.lathe((-.44,0,.0),[(.03,0),(.035,.10),(.03,.105),(.001,.10)],'#d8b13a',12); s.glass((.44,0,-.05),fill='#e9f3f2',foam=False)
    return s
@st('s9')
def s9(): return s1(True,'s9')

# ---------- 2 手搖飲 ----------
def cup(s,c,h=.15,r=.042,tea='#b5763a',pearl=True,lid='#ffffff',lab='好茶',col='#2f9d8f',straw='#ff7a3c'):
    x,y,z=c; s.lathe((x,y,z),[(r*.74,0),(r*.76,.004),(r*.98,h*.90)],tea,14,gloss=.5,ink=.7); 
    if pearl:
        g=np.random.default_rng(int(abs(x*1e3))+3)
        for i in range(9): a=g.uniform(-1.3,1.3); s.ball((x+np.sin(a)*r*.74,y+h*g.uniform(.05,.22),z+np.cos(a)*r*.74),r*.13,'#1d0f0a',nu=6,nv=4,ink=0)
    s.lathe((x,y,z),[(r*1.04,h*.90),(r*1.05,h*.95),(.001,h*.955)],lid,14,ink=.6); im=canvas(128,64,col,.1); D=ImageDraw.Draw(im); text(D,(32,32),lab,'reg',32,rgb('#fff6da')); text(D,(96,32),lab,'reg',32,rgb('#fff6da')); s.lathe((x,y,z),[(r*.90,h*.34),(r*.965,h*.68)],np.roll(arr(im),32,1),14,ink=0,w=80); s.cyl((x+.008,y+h*.9,z),(x+.018,y+h*1.42,z-.004),.0055,.0055,straw,6,ink=.5)
@st('s2')
def s2():
    s=Set('s2'); W,D,H=6.4,3.0,2.9; wall=np.vstack([u8(fabric('#ffd75a',1024,220,3,.12,'#ffc02e')),tiles(1024,240,40,9,'#fdfaf0','#f3ecd8','#cfe0d8',3,.05)]); room(s,W,D,H,wall,tiles(640,640,12,12,'#d9c7a2','#cdb88f','#a8936c',4,.06),'#fff1cc'); s.amb=np.array([.52,.48,.46])
    # 菜單燈箱
    im=canvas(1100,330,'#fff8e2',.05); d=ImageDraw.Draw(im); 
    cols=[('原味茶',['春水綠茶 30','老派紅茶 30','四季春 35','炭焙烏龍 35']),('奶茶',['珍珠奶茶 65','布丁奶茶 70','芋頭鮮奶 80','仙草凍奶 65']),('鮮果',['檸檬多多 60','百香綠茶 60','冬瓜檸檬 50','金桔蘆薈 55'])]
    for i,(t,L) in enumerate(cols):
        x=30+i*356; d.rounded_rectangle((x,20,x+330,82),16,fill=rgb(['#2f9d8f','#c8622a','#e0486a'][i])); text(d,(x+165,51),t,'reg',48,rgb('#fff6da'))
        for j,l in enumerate(L): a,b=l.split(); text(d,(x+10,122+j*52),a,'kai',38,rgb('#3a2418'),anchor='lm'); text(d,(x+322,122+j*52),b,'pot',36,rgb('#c8322c'),anchor='rm')
    s.quad((0,1.05,-2.55),(1.30,0,0),(0,.39,0),arr(im),10,4,glow=.8,w=1000,ink=.5); s.box((0,1.05,-2.62),(2.7,.86,.10),'#7a4a2a')
    im=canvas(700,150,'#2f9d8f',.1); d=ImageDraw.Draw(im); text(d,(350,76),'嗶一下茶飲','reg',108,rgb('#fff3c4'),6,rgb('#0f4a46')); s.quad((0,1.62,-2.5),(.98,0,0),(0,.20,0),arr(im),6,2,glow=.6,w=560)
    # 後場工作台：茶桶、封口機、杯子
    s.box((0,FL+.46,-2.35),(5.2,.92,.60),tiles(512,100,24,3,'#f7f1e2','#eadfc4','#b9c9c2',5,.04)); s.box((0,FL+.94,-2.35),(5.3,.05,.66),'#d9dcd4',gloss=.3)
    for i,x in enumerate((-1.05,-.76,-.47)):
        s.lathe((x,FL+.965,-2.35),[(.12,0),(.125,.02),(.125,.36),(.10,.39),(.03,.41),(.001,.42)],'#c9cfcc',16,gloss=.6); im=canvas(64,64,['#7a3a1a','#5f8f3a','#c98a2a'][i],.1); text(ImageDraw.Draw(im),(32,32),'紅綠烏'[i],'reg',44,rgb('#fff3c4')); s.quad((x,FL+1.17,-2.222),(.055,0,0),(0,.055,0),arr(im),1,1,ink=0); s.cyl((x,FL+1.02,-2.22),(x,FL+1.0,-2.17),.014,.012,'#3a3030',6)
    s.box((.60,FL+1.16,-2.35),(.30,.40,.34),'#e9e6da'); s.box((.60,FL+1.10,-2.17),(.20,.16,.02),'#3a4148'); s.box((.60,FL+1.31,-2.175),(.18,.05,.01),'#ff6a4a',glow=.6,ink=.2)
    for i in range(5): s.lathe((.95+i*.12,FL+.965,-2.30),[(.036,0),(.046,.03),(.046,.34+.05*(i%3)),(.050,.35+.05*(i%3)),(.001,.35+.05*(i%3))],['#ffffff','#fdf3dc'][i%2],12,ink=.7)
    # 前場小吧台與植栽、氣球燈
    for sx in(-1,1):
        x=sx*1.55; s.lathe((x,FL,-1.5),[(.15,0),(.19,.30),(.17,.31),(.001,.28)],'#c8622a',14); g=np.random.default_rng(4+sx)
        for i in range(16): a=g.uniform(0,6.28); q=g.uniform(.15,.42); h=g.uniform(.5,1.15); p=np.array([x,FL+.3,-1.5]); e=p+[np.cos(a)*q,h,np.sin(a)*q]; s.wire([p,(p+e)/2+[0,.12,0],e],np.array([.012,.03,.008]),['#3f8f4a','#66b04e','#2c6f3a'][i%3],5,ink=.6)
    for i,(x,z) in enumerate(((-.95,-1.7),(0,-2.0),(.95,-1.7))): s.wire([(x,2.1,z),(x,1.42,z)],.006,'#5a4030',4,ink=.3); s.ball((x,1.33,z),.10,['#ffb45a','#fff0c0','#ff9a8a'][i],glow=.85,noao=True)
    s.light((0,1.9,.3),'#fff2d8',2.2,2.0).light((-1.2,1.5,-1.5),'#ffe6b8',1.2,1.4).light((1.2,1.5,-1.5),'#ffe6b8',1.2,1.4).light((0,1.2,-1.9),'#fff6d8',1.0,1.2,False)
    w=planks(512,512,8,'#d9a45e',4,True,.14); base_table(s,w,skirt=.05)
    cup(s,(-.29,0,.10)); cup(s,(-.385,0,.0),tea='#8fb04a',pearl=False,col='#e0486a',straw='#ffd23f'); cup(s,(.29,0,.07),tea='#d9a26a',col='#c8622a',straw='#3f7fd0'); cup(s,(.37,0,-.08),tea='#a3622e'); cup(s,(-.47,0,.08),tea='#e8c04a',pearl=False)
    # 一大袋飲料
    b=canvas(200,200,'#f7f1e0',.06); d=ImageDraw.Draw(b); text(d,(100,80),'嗶','reg',100,rgb('#2f9d8f')); text(d,(100,160),'十八杯','pot',38,rgb('#c8322c')); s.box((.53,.10,.04),(.20,.20,.14),'#efe6d0',front=arr(b),R=(0,-14,0)); return s
# ---------- 3 飲茶 ----------
def steamer(s,c,r=.09,n=1,kind='dump',lid=False):
    x,y,z=c
    for k in range(n): s.lathe((x,y+k*.045,z),[(r*.94,0),(r,.004),(r,.036),(r*.95,.044),(r*.88,.044),(r*.86,.018),(.001,.018)],u8(stripes(fabric('#d9a85a',64,64,3,.15),'#a8752e',12,.2,False)),20,w=32)
    y=y+(n-1)*.045
    if lid: s.lathe((x,y+.044,z),[(r,0),(r*.8,.022),(.02,.034),(.018,.05),(.001,.05)],'#c9954a',18); return
    for i in range(4): a=i*np.pi/2+.5; s.ball((x+np.cos(a)*r*.42,y+.034,z+np.sin(a)*r*.42),r*.30,{'dump':'#fbeee0','siu':'#f2c03a','bao':'#ffffff'}[kind],(1,.75,1),10,7,gloss=.4,ink=.6); 
    if kind=='siu':
        for i in range(4): a=i*np.pi/2+.5; s.ball((x+np.cos(a)*r*.42,y+.052,z+np.sin(a)*r*.42),r*.13,'#ff7a3c',(1,.7,1),6,5,ink=.3)
@st('s3')
def s3():
    s=Set('s3'); W,D,H=7.2,4.2,3.2; wall=u8(plaid(fabric('#a81c22',1024,460,3,.16,'#7d1218'),[('#c98a2a',.03,0,.5)],16)); room(s,W,D,H,wall,u8(plaid(fabric('#8a1a1e',640,640,3,.14),[('#d9a53a',.06,0,.5),('#5d1014',.3,.5,.4)],8)),'#d9b36a'); s.amb=np.array([.44,.36,.34])
    # 金龍鳳屏風：大圓雙喜
    im=canvas(760,420,'#c4161c',.12); d=ImageDraw.Draw(im)
    for i in range(7): d.arc((60+i*6,-40+i*6,700-i*6,600-i*6),190,350,fill=rgb('#e8b23a'),width=3)
    text(d,(380,215),'囍','reg',300,rgb('#f7c94a'),6,rgb('#7a1010')); 
    for sx,ch in((110,'龍'),(650,'鳳')): text(d,(sx,215),ch,'reg',170,rgb('#f0b63a'),5,rgb('#7a1010'))
    s.quad((0,.90,-D+.06),(1.55,0,0),(0,.82,0),arr(im),8,6,w=700,ink=.6); s.box((0,.90,-D+.03),(3.24,1.78,.05),'#d9a53a')
    # 櫃台（右後）：尿遁的目的地
    s.box((0,FL+.44,-3.45),(1.5,.88,.45),planks(256,160,8,'#6a2a1c',3)); s.box((0,FL+.90,-3.45),(1.62,.05,.54),'#e0b04a',gloss=.4); register(s,(-.42,FL+.925,-3.42)); cat(s,(.48,FL+.925,-3.42),1.3); im=canvas(220,90,'#7a1010',.1); text(ImageDraw.Draw(im),(110,45),'櫃 檯','reg',64,rgb('#f7c94a')); s.quad((0,FL+.52,-3.215),(.36,0,0),(0,.145,0),arr(im),1,1,w=150)
    for sx in(-1,1): 
        s.cyl((sx*1.75,FL,-2.55),(sx*1.75,2.4,-2.55),.13,.13,'#b3181c',16); s.lathe((sx*1.75,FL,-2.55),[(.20,0),(.20,.10),(.14,.13)],'#d9a53a',16)
        im=canvas(90,420,'#e8b53a',.1); text(ImageDraw.Draw(im),(45,210),['一盅兩件','歎茶聊天'][sx>0],'reg',78,rgb('#7a1010'),vert=True); s.quad((sx*1.75,.78,-2.415),(.085,0,0),(0,.42,0),arr(im),1,4,w=80,ink=.5)
    # 後面圓桌白桌巾
    for (x,z) in((-1.20,-2.10),(1.24,-2.05),(-2.45,-3.0),(2.45,-3.0)):
        s.table((x,FL,z),.50,.74,'#fbf6ea',skirt=.45,seg=24,leg=False); steamer(s,(x-.12,FL+.745,z+.12),.085,2,'dump'); steamer(s,(x+.16,FL+.745,z-.05),.085,1,'siu')
        for k in range(4):
            a=k*1.57+.7; q=(x+np.cos(a)*.74,z+np.sin(a)*.66)
            if abs(q[0])>.80 and q[1]<-1.5: chair(s,(q[0],FL,q[1]),-90-np.degrees(a),'#c4161c','#d9a53a')
    # 走道旁的盆栽和滅火器（阿姨裝沒事的時候會盯著看）
    s.lathe((-.60,FL,-1.55),[(.10,0),(.13,.05),(.14,.22),(.11,.24),(.001,.22)],'#2f6f9a',16,gloss=.5); g=np.random.default_rng(4)
    for k in range(13): a=k*2.4; L=.40+.22*g.random(); s.wire([(-.60,FL+.22,-1.55),(-.60+np.cos(a)*L*.25,FL+.22+L*.7,-1.55+np.sin(a)*L*.25),(-.60+np.cos(a)*L*.62,FL+.22+L*.82,-1.55+np.sin(a)*L*.62)],np.array([.012,.026,.004]),['#2f7a3c','#3f9a4a','#256a34'][k%3],4,ink=.5)
    s.cyl((-.56,FL+.02,-2.75),(-.56,FL+.40,-2.75),.075,.075,'#d8201c',14,gloss=.5); s.ball((-.56,FL+.40,-2.75),.075,'#d8201c',(1,.6,1)); s.cyl((-.56,FL+.42,-2.75),(-.56,FL+.50,-2.75),.022,.022,'#2a2a2a',8); s.wire([(-.56,FL+.48,-2.75),(-.47,FL+.44,-2.72),(-.46,FL+.22,-2.70)],.013,'#1f1f1f',5)
    im=canvas(90,120,'#fff6e0',.05); d=ImageDraw.Draw(im); text(d,(45,38),'滅火','reg',34,rgb('#c8201c')); text(d,(45,82),'器','reg',34,rgb('#c8201c')); s.quad((-.56,FL+.22,-2.673),(.035,0,0),(0,.047,0),arr(im),1,1,w=60)
    # 水晶燈
    for x,z in((-.85,-2.0),(.85,-2.0)):
        s.wire([(x,2.4,z),(x,1.6,z)],.01,'#d9a53a',5); s.lathe((x,1.28,z),[(.02,0),(.14,.10),(.20,.20),(.10,.30),(.02,.34)],'#ffe9a8',14,glow=.8,noao=True)
        for k in range(8): a=k*.785; s.ball((x+np.cos(a)*.2,1.40,z+np.sin(a)*.2),.035,'#fff6d0',glow=1.,nu=8,nv=6,noao=True,ink=.4)
    s.light((-.85,1.4,-1.9),'#ffd890',1.5,1.4,False).light((.85,1.4,-1.9),'#ffd890',1.5,1.4,False).light((0,1.9,.2),'#ffe8c0',2.4,1.8).light((0,1.0,-2.9),'#ffcf80',1.2,1.0,False)
    base_table(s,u8(fabric('#fbf5e8',512,512,4,.06,'#e6dcc8')),skirt=.36,n=3.); steamer(s,(-.265,0,.12),.085,1,'dump'); steamer(s,(-.42,0,-.02),.085,3,lid=True); steamer(s,(.275,0,.13),.085,1,'siu'); steamer(s,(.55,0,.06),.085,2,'bao')
    s.lathe((.335,0,-.02),[(.035,0),(.055,.02),(.058,.05),(.035,.078),(.02,.082),(.008,.095),(.001,.096)],'#f4efe2',16,gloss=.5); s.wire([(.390,.03,-.02),(.417,.052,-.02),(.430,.07,-.02)],np.array([.012,.008,.007]),'#f4efe2',6); s.bowl((-.33,0,.26),.028,h=.035); s.bowl((.36,0,.22),.028,h=.035); sticks(s,(.30,0,.44),-.1); return s
# ---------- 4 海產店 ----------
@st('s4')
def s4():
    s=Set('s4'); W,D,H=7.0,4.4,3.0; sky=fabric('#132a5e',1024,430,3,.25,'#2a4f8f'); sky[250:]=fabric('#0f3a5a',1024,180,4,.35,'#1f6a86',0); im=Image.fromarray(u8(sky)[...,::-1].copy()); d=ImageDraw.Draw(im); g=np.random.default_rng(3)
    for i in range(70): x,y=g.uniform(0,1024),g.uniform(0,200); r=g.uniform(1,2.6); d.ellipse((x-r,y-r,x+r,y+r),fill=rgb('#e9f2ff'))
    d.ellipse((700,40,780,120),fill=rgb('#ffe9a8')); 
    for i in range(9): x=60+i*112+g.uniform(-20,20); d.polygon([(x-26,252),(x+30,252),(x+22,268),(x-18,268)],fill=rgb('#0a1a30')); d.line((x,252,x,226),fill=rgb('#0a1a30'),width=3); d.ellipse((x-7,218,x+7,232),fill=rgb('#ffe27a')); d.line((x,272,x,330),fill=rgb('#e8c25a'),width=5)
    room(s,W,D,H,arr(im),planks(640,640,14,'#5a3a2a',3),'#20303f',side=planks(512,256,12,'#2f5a6a',4)); s.G[0]['glow']=.55; s.amb=np.array([.30,.34,.46])
    # 橫梁招牌
    s.box((0,1.42,-2.9),(4.6,.10,.10),'#6a4426'); im=canvas(760,150,'#e9dcb8',.1); d=ImageDraw.Draw(im); text(d,(380,76),'現 撈 仔 海 產','reg',108,rgb('#c8261f'),5,rgb('#ffffff')); s.quad((0,1.22,-2.84),(1.05,0,0),(0,.205,0),arr(im),6,2,glow=.25,w=640,ink=.7)
    # 魚缸牆
    for i,(x,y) in enumerate(((-1.35,FL+.62),(-1.35,FL+1.36),(1.35,FL+.62),(1.35,FL+1.36))):
        t=canvas(260,150,'#2f9fc4',.18,i+3,'#7fe0ea'); d=ImageDraw.Draw(t); g=np.random.default_rng(i)
        for k in range(6): 
            a,b=g.uniform(30,230),g.uniform(30,120); sg=g.choice([-1,1]); c=['#ff8a4a','#f2d27a','#d8d8e0','#c84a3a'][int(g.integers(4))]; d.ellipse((a-22,b-10,a+22,b+10),fill=rgb(c),outline=rgb('#3a1a14'),width=2); d.polygon([(a+sg*20,b),(a+sg*36,b-11),(a+sg*36,b+11)],fill=rgb(c)); d.ellipse((a-sg*14-3,b-5,a-sg*14+3,b+1),fill=rgb('#111111'))
        for k in range(9): a,b=g.uniform(10,250),g.uniform(5,140); d.ellipse((a-3,b-3,a+3,b+3),outline=rgb('#e6fbff'),width=2)
        s.box((x,y,-2.75),(1.0,.62,.42),'#1f4a5a'); s.quad((x,y,-2.535),(.46,0,0),(0,.27,0),arr(t),5,3,glow=.75,w=260,ink=.4)
    s.box((-1.35,FL+.15,-2.75),(1.1,.30,.5),'#3a2a22'); s.box((1.35,FL+.15,-2.75),(1.1,.30,.5),'#3a2a22')
    # 冰台上的魚
    s.box((0,FL+.42,-2.45),(1.5,.84,.55),planks(256,128,8,'#7a4a2a',5)); s.box((0,FL+.88,-2.45),(1.55,.10,.60),'#dff2f7',gloss=.4)
    for i in range(6): x=-.60+i*.24; s.ball((x,FL+.97,-2.42),.10,['#d8794a','#9fb4c4','#e0a03a'][i%3],(.42,.34,1.15),12,8,gloss=.4); s.ball((x-.02,FL+.99,-2.32),.012,'#111111',ink=0,nu=6,nv=4)
    # 浮球、漁網
    g=np.random.default_rng(5)
    for i in range(9): x=-1.9+i*.475; s.ball((x,1.36-.16*np.sin(i*.9)**2,-2.15),.075,['#e8622a','#f2c03a','#f4efe2'][i%3],nu=10,nv=7); s.wire([(x,1.42,-2.15),(x+.475,1.42-.0,-2.15)],.008,'#d9c79a',4,ink=.3)
    for i,(x,z) in enumerate(((-.75,-1.5),(.78,-1.6),(0,-2.1))): s.wire([(x,2.2,z),(x,1.18,z)],.007,'#1a1a20',4); s.lathe((x,1.10,z),[(.10,0),(.04,.07),(.03,.09)],'#2f6a5a',12); s.ball((x,1.085,z),.045,'#fff0b0',glow=1.,noao=True)
    s.light((-.75,1.0,-1.4),'#ffd58a',1.3,1.1,False).light((.78,1.0,-1.5),'#ffd58a',1.3,1.1,False).light((0,1.8,.2),'#ffe2b0',2.3,1.6).light((-1.35,.2,-2.2),'#6fe0ff',.9,.8,False).light((1.35,.2,-2.2),'#6fe0ff',.9,.8,False)
    for (x,z) in((-1.0,-1.55),(1.05,-1.5)): s.table((x,FL,z),.40,.72,'#2f6f9a',seg=20); s.stool((x-.5,FL,z+.2),'#2f7fc0'); s.stool((x+.45,FL,z+.3),'#2f7fc0'); s.bottle((x,FL+.725,z)); dish_food(s,(x+.12,FL+.725,z+.1),.09,'shrimp',int(x*10)+20)
    base_table(s,planks(512,512,7,'#b8743c',6,True,.2),skirt=.06)
    # 龍蝦大盤
    x,y,z=-.30,0,.12; s.plate((x,y,z),.115,rim='#2f8fc4'); R='#e8432a'; s.ball((x-.02,.045,z),.05,R,(1.25,.62,.72),14,8,gloss=.5)
    for i in range(5): s.ball((x+.035+i*.017,.04-i*.002,z+.004*i),.036-i*.004,['#f0603a',R][i%2],(.6,.6,.95),10,6,gloss=.4)
    for sg in(-1,1): s.wire([(x-.05,.05,z+sg*.02),(x-.085,.065,z+sg*.055),(x-.06,.06,z+sg*.085)],np.array([.010,.013,.012]),R,6); s.ball((x-.035,.06,z+sg*.093),.028,R,(1.2,.5,.6),9,6,gloss=.5); s.wire([(x-.075,.055,z+sg*.012),(x-.13,.11,z+sg*.05),(x-.10,.15,z+sg*.10)],.0028,'#b32a18',4,ink=.4)
    dish_food(s,(.28,0,.10),.095,'fish',5); dish_food(s,(.455,0,-.01),.09,'clam',8); s.bottle((-.45,0,.06)); s.bottle((-.40,0,-.035)); s.bottle((.31,0,-.03),'#7a2a1c',lab='#f7d36a',txt='高粱',h=.22); s.glass((.35,0,.24)); s.glass((-.36,0,.26)); return s
# ---------- 5 西餐廳 ----------
@st('s5')
def s5():
    s=Set('s5'); W,D,H=6.0,3.4,3.0; wall=np.vstack([u8(fabric('#5a1626',1024,300,3,.22,'#7d2436')),planks(1024,160,20,'#3a1a16',4)]); room(s,W,D,H,wall,planks(640,640,14,'#4a2418',3),'#24100f'); s.amb=np.array([.26,.20,.28])
    # 夜雨窗
    im=canvas(420,520,'#16264a',.2,3,'#2c4a7a'); d=ImageDraw.Draw(im); g=np.random.default_rng(3)
    for i in range(11): 
        x=i*40; h=g.uniform(120,330); d.rectangle((x,520-h,x+36,520),fill=rgb(['#0d1730','#122044','#0a1226'][i%3]))
        for a in range(3):
            for b in range(int(h//26)):
                if g.random()<.5: d.rectangle((x+5+a*10,520-h+8+b*26,x+11+a*10,520-h+20+b*26),fill=rgb(['#ffd86a','#ffb04a','#9fd0ff'][int(g.integers(3))]))
    for i in range(120): x,y=g.uniform(0,420),g.uniform(0,500); d.line((x,y,x-4,y+g.uniform(12,30)),fill=rgb('#9fc0e8'),width=2)
    for x in(-1.05,1.05):
        s.box((x,.72,-D+.03),(1.06,1.62,.08),'#2a120e'); s.quad((x,.72,-D+.08),(.46,0,0),(0,.74,0),arr(im),5,7,glow=.65,w=380,ink=.5); s.box((x,.72,-D+.095),(.03,1.48,.02),'#2a120e'); s.box((x,.80,-D+.095),(.92,.03,.02),'#2a120e')
        for sg in(-1,1):
            P=[];n=7
            for i in range(n): s.cyl((x+sg*(.50+i*.035),1.70,-D+.17+.02*(i%2)),(x+sg*(.56+i*.032),-.55,-D+.17+.02*(i%2)),.03,.045,['#9a1c30','#7a1424'][i%2],7,ink=.5)
    # 畫、壁燈
    im=canvas(260,320,'#c9a05a',.1); d=ImageDraw.Draw(im); d.rectangle((26,26,234,294),fill=rgb('#2a3a4a')); d.ellipse((80,70,180,190),fill=rgb('#e8b98a')); d.pieslice((40,170,220,380),180,360,fill=rgb('#7a2a3a')); d.pieslice((74,50,186,150),180,360,fill=rgb('#2a1612')); s.quad((0,.88,-D+.06),(.26,0,0),(0,.32,0),arr(im),2,3,w=200)
    for sx in(-1,1): s.wire([(sx*.42,.66,-D+.05),(sx*.42,.62,-D+.14),(sx*.42,.72,-D+.16)],.012,'#c9953a',6); s.lathe((sx*.42,.72,-D+.16),[(.03,0),(.065,.10),(.06,.11)],'#ffd890',10,glow=.9,noao=True); s.light((sx*.42,.85,-D+.35),'#ffb45a',1.0,.7,False)
    for (x,z) in((-1.0,-1.9),(1.0,-1.95)):
        s.table((x,FL,z),.38,.74,'#f4ead8',skirt=.42,seg=22,leg=False); s.lathe((x,FL+.745,z),[(.03,0),(.008,.02),(.008,.05),(.02,.06),(.001,.06)],'#c9953a',10); s.cyl((x,FL+.80,z),(x,FL+.90,z),.011,.011,'#fff6e0',7); s.ball((x,FL+.925,z),.014,'#ffd23f',(.7,1.6,.7),8,6,glow=1.,noao=True,ink=0); s.light((x,FL+1.05,z),'#ffb04a',.8,.5,False)
        for sg in(-1,1): s.lathe((x+sg*.16,FL+.745,z+.06),[(.028,0),(.004,.008),(.004,.07),(.03,.10),(.034,.14),(.027,.17)],'#dfeef2',12,gloss=.6,ink=.5); s.box((x+sg*.56,FL+.62,z-.02),(.05,.70,.36),'#4a2018')
    s.light((0,1.7,.3),'#ffd8a0',1.9,1.3).light((0,.35,-.15),'#ffb050',1.2,.55,False)
    base_table(s,u8(fabric('#f8f0e2',512,512,4,.07,'#e2d2c0')),skirt=.40,n=3.)
    for sx in(-1,1): x=sx*.52; s.lathe((x,0,-.02),[(.030,0),(.004,.008),(.004,.075),(.032,.105),(.037,.145),(.029,.175)],'#dfeef2',14,gloss=.8,ink=.6); s.lathe((x,0,-.02),[(.004,.078),(.030,.105),(.033,.128),(.001,.128)],'#8a1226',12,ink=.3)
    s.lathe((.44,0,-.05),[(.012,0),(.02,.01),(.02,.02),(.028,.022),(.028,.10),(.012,.13),(.012,.19),(.015,.195)],'#3a4a2a',12,gloss=.6)
    return s
# ---------- 6 廟口辦桌 ----------
@st('s6')
def s6():
    s=Set('s6'); W,D,H=9.0,6.0,3.6; sky=u8(fabric('#2a1240',1024,410,3,.3,'#5a2060')); s.quad((0,FL+H/2+.2,-D),(W/2,0,0),(0,H/2+.3,0),sky,16,8,ink=0,glow=.5); s.quad((0,FL,-2.2),(W/2,0,0),(0,0,-3.9),tiles(768,768,18,18,'#6a5a52','#5d4e48','#3a302e',4,.10),24,20,ink=0); s.amb=np.array([.36,.26,.42])
    # 廟：屋簷、龍柱、燈籠
    z=-4.6; s.box((0,FL+.10,z),(5.0,.20,1.2),'#8a7a70'); s.box((0,FL+1.1,z-.4),(4.6,1.9,.12),'#8f1f1c'); im=canvas(300,360,'#b3201c',.12); d=ImageDraw.Draw(im); 
    for a in(0,1): d.rounded_rectangle((14+a*143,12,143+a*143,348),8,outline=rgb('#e8b23a'),width=6); [d.ellipse((30+a*143+i*25,60+j*44,46+a*143+i*25,76+j*44),fill=rgb('#f0c04a')) for i in range(4) for j in range(6)]
    s.quad((0,FL+.98,z-.30),(.62,0,0),(0,.76,0),arr(im),3,4,w=240,ink=.6)
    im=canvas(560,130,'#1f3a6a',.1); d=ImageDraw.Draw(im); text(d,(280,66),'好 客 宮','reg',100,rgb('#f7c94a'),4,rgb('#0f1a30')); s.quad((0,FL+1.98,z+.05),(.72,0,0),(0,.165,0),arr(im),4,2,w=440,ink=.8,glow=.3)
    for x in(-1.7,-.95,.95,1.7): 
        s.cyl((x,FL+.2,z+.2),(x,FL+2.1,z+.2),.10,.10,'#7a8a86',12); t=np.linspace(0,6*np.pi,46); s.wire(np.stack([x+np.sin(t)*.115,FL+.25+t/t[-1]*1.75,z+.2+np.cos(t)*.115],1),.032,'#d9a53a',6,ink=.6)
    for lv,(w,y) in enumerate(((2.9,FL+2.30),(1.7,FL+2.85))):
        n=25; t=np.linspace(-1,1,n); c=y+.10+.38*np.abs(t)**3.2; P=[];U=[];T=[]
        for i in range(n):
            for (dy,dz) in((.24,-.55),(.0,.10),(-.16,.62)): P.append((t[i]*w,c[i]+dy,z+dz)); U.append((i/(n-1),{.24:0,.0:.5,-.16:1}[dy]))
        for i in range(n-1):
            for k in range(2): a=i*3+k; T+=[(a,a+1,a+3),(a+3,a+1,a+4)]
        rf=u8(stripes(fabric('#e07a2a',512,96,3,.2,'#c84a1c'),'#8a2f14',48,.25)); s.add((np.array(P),np.array(T),np.array(U)),rf,w=400); s.wire([(t[i]*w,c[i]+.27,z-.52) for i in range(n)],.055,'#2f8f6a',7); s.wire([(t[i]*w,c[i]-.15,z+.63) for i in range(n)],.035,'#e8b23a',6)
        for sg in(-1,1): s.wire([(sg*w,c[-1]+.25,z-.5),(sg*(w+.18),c[-1]+.55,z-.45),(sg*(w+.08),c[-1]+.85,z-.42),(sg*(w-.12),c[-1]+.88,z-.42)],np.array([.06,.05,.035,.01]),'#d8432b',7)
    # 紅白帆布與成排燈籠
    for i in range(7): 
        for j in range(2): x=-2.0+i*.8; s.lantern((x,1.36+.05*np.sin(i*1.3)+j*.0,-2.9-j*1.0),.13,None if i%2 else '福',col='#e0301f',glow=.85,cord=.14)
    s.wire([(-3.2,1.62,-2.9),(3.2,1.62,-2.9)],.01,'#2a1512',4); s.wire([(-3.2,1.62,-3.9),(3.2,1.62,-3.9)],.01,'#2a1512',4)
    # 電子花車
    s.box((-2.1,FL+.75,-3.5),(1.5,1.2,.6),'#c4286a'); im=canvas(360,260,'#3a1060',.2); d=ImageDraw.Draw(im); 
    for r_,c_ in((110,'#ff4fa0'),(82,'#ffd23f'),(54,'#4fe0ff')): d.ellipse((180-r_,130-r_,180+r_,130+r_),outline=rgb(c_),width=14)
    text(d,(180,130),'讚','reg',80,rgb('#ffffff')); s.quad((-2.1,FL+.86,-3.19),(.68,0,0),(0,.46,0),arr(im),4,3,glow=.9,w=280)
    # 一堆紅桌
    P=[(-1.1,-1.7),(1.15,-1.75),(-.35,-2.7),(.75,-3.0),(-1.75,-2.8),(2.1,-2.6),(-2.5,-1.8),(2.6,-1.7)]
    for i,(x,z2) in enumerate(P):
        s.table((x,FL,z2),.44,.70,'#d8232a',skirt=.30,seg=20,leg=False); dish_food(s,(x-.1,FL+.705,z2+.08),.10,['fish','shrimp','chicken','greens'][i%4],i+30); s.bottle((x+.16,FL+.705,z2-.1),['#2f7a3c','#e8622a','#8a4a1c'][i%3])
        if i<4: dish_food(s,(x+.13,FL+.705,z2+.12),.08,['clam','tofu'][i%2],i+40)
        for k in range(5): a=k*1.256+.4*i; s.stool((x+np.cos(a)*.62,FL,z2+np.sin(a)*.55),['#e0312a','#2f6fd0'][(k+i)%2],.44)
    s.light((0,1.9,.3),'#ffe0b8',2.3,1.6).light((-1.2,1.3,-2.4),'#ff7a4a',1.4,1.3,False).light((1.2,1.3,-2.4),'#ff7a4a',1.4,1.3,False).light((-2.0,.7,-2.7),'#ff5ac0',1.4,1.1,False).light((0,1.2,-3.8),'#ffc06a',1.6,1.6,False)
    base_table(s,u8(fabric('#d8232a',512,512,4,.10,'#f04a4a')),skirt=.30,n=3.); pass
    dish_food(s,(-.42,0,.22),.075,'tofu',3); s.bowl((.43,0,.24),.05); s.glass((-.40,0,.06)); s.glass((.42,0,.06),fill='#e8622a',foam=False); s.bottle((-.45,0,-.04),'#e8622a',lab='#ffffff',txt='果汁'); s.bottle((.46,0,-.04)); return s
# ---------- 7 日本料理 ----------
@st('s7')
def s7():
    s=Set('s7'); W,D,H=5.6,3.0,2.7; s.amb=np.array([.30,.27,.30])
    tt=np.concatenate([np.concatenate([u8(stripes(fabric('#b9b070',256,128,3+i+j,.10,'#9a9455',0),'#a39a5c',60,.3,False)) for i in range(3)],1) for j in range(6)],0); tt=tt.copy(); 
    for i in range(4): tt[:,max(0,min(tt.shape[1]-1,i*256-4)):i*256+4]=(hexc('#2a3a2a')*255).astype('u1')
    for j in range(7): tt[max(0,j*128-3):j*128+3]=(hexc('#2a3a2a')*255).astype('u1')
    s.quad((0,FL,-.7),(W/2,0,0),(0,0,-2.3),tt,22,20,ink=0); s.quad((0,FL+H,-.7),(W/2,0,0),(0,0,2.3),planks(512,512,12,'#5a3a22',3),12,12,ink=0)
    for sx in(-1,1): s.quad((sx*W/2,FL+H/2,-.7),(0,0,2.3),(0,H/2,0),u8(fabric('#d9cba8',256,256,5,.08)),10,8,ink=0)
    # 後牆：左右紙門，中間開向庭園
    def shoji(x,w,sil=None,glow=.55):
        im=canvas(300,520,'#fbeecb',.06); d=ImageDraw.Draw(im)
        if sil=='bamboo':
            for k,xx in enumerate((60,110,230)): d.line((xx,520,xx+12,0),fill=rgb('#d3bd8a'),width=12); [d.ellipse((xx+4+18*q,60+q*90+k*30,xx+70+18*q,78+q*90+k*30),fill=rgb('#cdb682')) for q in range(4)]
        for i in range(5): d.line((i*75,0,i*75,520),fill=rgb('#4a2a18'),width=9)
        for j in range(8): d.line((0,j*74,300,j*74),fill=rgb('#4a2a18'),width=7)
        s.box((x,FL+1.02,-D),(w,2.04,.05),'#4a2a18'); s.quad((x,FL+1.06,-D+.03),(w/2-.05,0,0),(0,.94,0),arr(im),4,8,glow=glow,w=260,ink=.4)
    shoji(-1.45,.92,'bamboo'); shoji(1.45,.92,'bamboo'); shoji(-2.4,.92); shoji(2.4,.92); s.box((0,FL+2.12,-D),(W,.14,.12),'#3a2012'); s.quad((0,FL+2.42,-D+.02),(W/2,0,0),(0,.24,0),u8(fabric('#e2d4b0',512,64,3,.07)),12,2,ink=0)
    # 庭園
    gz=-4.1; s.quad((0,FL+1.1,-4.9),(2.2,0,0),(0,1.3,0),u8(fabric('#1a2f3f',400,240,3,.3,'#2f5566')),8,5,glow=.5,ink=0); s.quad((0,FL-.04,-3.9),(2.0,0,0),(0,0,-.95),u8(fabric('#5a6a5a',256,128,3,.3,'#8a9a80')),8,5,ink=0)
    g=np.random.default_rng(3)
    for i in range(13): x=-1.05+i*.17+g.uniform(-.05,.05); s.cyl((x,FL,-4.6+g.uniform(-.1,.1)),(x+g.uniform(-.08,.08),2.0,-4.6),.03,.026,['#5f8f4a','#7aa85a','#4a7a3c'][i%3],7,ink=.7)
    for i in range(46): x,y=g.uniform(-1.1,1.1),g.uniform(-.1,1.6); a=g.uniform(-.9,.9); s.wire([(x,y,-4.45),(x+np.cos(a)*.10,y+np.sin(a)*.10,-4.42),(x+np.cos(a)*.2,y+np.sin(a)*.16-.04,-4.40)],np.array([.004,.018,.003]),['#5f9a4a','#8ac060','#3f7a3a'][i%3],4,ink=.4)
    s.ball((-.62,FL+.02,-3.9),.20,'#6a7068',(1.2,.7,.9)); s.ball((-.28,FL-.02,-3.75),.13,'#7a8078',(1.2,.6,.9)); s.lathe((.55,FL,-3.95),[(.14,0),(.10,.06),(.06,.12),(.06,.34),(.16,.40),(.16,.58),(.24,.62),(.05,.76),(.001,.80)],'#8a8a80',10); s.box((.55,FL+.49,-3.95),(.16,.13,.335),'#ffd27a',glow=.9,ink=.3)
    s.lathe((.02,FL,-3.72),[(.17,0),(.20,.16),(.17,.17),(.15,.10),(.001,.10)],'#6f756c',14); s.disc((.02,FL+.14,-3.72),.155,'#3f7f9a',16,2,ink=0,gloss=.6)
    # 掛軸與花
    im=canvas(170,420,'#efe2c0',.06); d=ImageDraw.Draw(im); text(d,(85,185),'客氣','yuji',118,rgb('#1c1412'),vert=True,gap=1.1); d.rectangle((62,330,104,372),fill=rgb('#b3201c')); 
    s.box((-.0,FL+2.42,-D+.05),(.01,.01,.01),'#000000'); s.quad((-1.92,.52,-1.9),(.10,0,-.12),(0,.44,0),arr(im),2,4,w=140)
    s.box((2.05,FL+.28,-1.9),(.36,.56,.36),'#3a2012'); s.lathe((2.05,FL+.56,-1.9),[(.12,0),(.14,.05),(.07,.12),(.001,.10)],'#2f4a5a',12)
    for i,(xx,yy,cl) in enumerate(((.10,.42,'#ff8fb0'),(-.12,.34,'#fff0e2'),(.02,.60,'#ff8fb0'))): s.wire([(2.05,FL+.64,-1.9),(2.05+xx,FL+.64+yy,-1.88)],.008,'#4a3a22',5); [s.ball((2.05+xx+np.cos(k*1.256)*.035,FL+.64+yy+np.sin(k*1.256)*.035,-1.87),.03,cl,(1,1,.5),7,5,ink=.4) for k in range(5)]
    # 行燈
    for x in(-1.25,1.3): s.box((x,FL+.32,-1.75),(.24,.56,.24),'#ffe6a8',glow=.85,noao=True); [s.box((x+a*.12,FL+.32,-1.75+b*.12),(.02,.62,.02),'#3a2012') for a in(-1,1) for b in(-1,1)]; s.box((x,FL+.63,-1.75),(.27,.02,.27),'#3a2012'); s.light((x,FL+.5,-1.5),'#ffc06a',1.1,.9,False)
    s.light((0,1.6,.2),'#ffe4b8',1.9,1.4).light((0,.8,-3.6),'#8fc8ff',.8,1.0,False)
    t=u8(fabric('#1c1214',512,512,4,.3,'#4a2a2a')); base_table(s,t,skirt=.07); k=len(s.G); s.lathe((0,-.01,TB['cz']),[(1.003,0),(1.012,.006),(1.003,.013)],'#b3201c',72,gloss=.5); warp(s.G[k:],4.)
    def sushi(x,z,n=4):
        s.box((x,.022,z),(.20,.014,.11),planks(96,48,3,'#c9954a',3)); [s.box((x+a*.07,.008,z),(.02,.016,.09),'#a8752e') for a in(-1,1)]
        for i in range(n): xx=x-.072+i*.048; s.ball((xx,.042,z+.012*(i%2)),.021,'#fffaf0',(.85,.62,1.5),9,6,ink=.5); s.ball((xx,.054,z+.012*(i%2)),.022,['#ff8a5a','#d8322a','#ffd08a','#f7b0a0'][i%4],(.9,.42,1.65),9,6,ink=.5,gloss=.4)
    sushi(-.28,.13); sushi(.29,.10,4); s.lathe((-.30,0,-.04),[(.026,0),(.034,.02),(.034,.06),(.014,.085),(.017,.11),(.014,.112)],'#e8dcc0',14,gloss=.5); s.bowl((-.36,0,.0),.026,'#e8dcc0','#2f4a5a',.028); s.bowl((.36,0,-.05),.026,'#e8dcc0','#2f4a5a',.028); s.box((.30,.010,.30),(.16,.018,.05),'#f4efe2'); sticks(s,(-.36,0,.34),1.45,.19,'#b3201c'); s.bowl((.42,0,.20),.04,'#1c1214','#b3201c',.05); return s
# ---------- 8 年夜飯 ----------
@st('s8')
def s8():
    s=Set('s8'); W,D,H=6.0,3.3,2.9; wall=u8(fabric('#c9241f',1024,480,3,.14,'#a81814')); im=Image.fromarray(wall[...,::-1].copy()); d=ImageDraw.Draw(im); 
    for i in range(16):
        for j in range(7): x,y=32+i*64+(j%2)*32,34+j*68; d.ellipse((x-13,y-13,x+13,y+13),outline=rgb('#d9762a'),width=3); d.ellipse((x-6,y-6,x+6,y+6),outline=rgb('#d9762a'),width=2)
    room(s,W,D,H,arr(im),u8(plaid(fabric('#7a2418',640,640,3,.12),[('#d9a53a',.05,0,.45)],9)),'#f0dcb0'); s.amb=np.array([.46,.36,.34])
    def scroll(x,t,h=1.5,w=.20,sz=100): im=canvas(int(w*640),int(h*640*.62),'#d8201c',.08,3); d=ImageDraw.Draw(im); a,b=im.size; d.rectangle((6,6,a-6,b-6),outline=rgb('#f2c23a'),width=5); text(d,(a/2,b/2),t,'reg',int(a*.72),rgb('#ffd84a') if 0 else rgb('#1a0f0c'),vert=True); s.quad((x,.72,-D+.04),(w/2,0,0),(0,h/2,0),arr(im),1,5,w=110,ink=.7)
    scroll(-1.02,'搶到帳單福氣多',1.62); scroll(1.02,'付完鈔票喜洋洋',1.62)
    im=canvas(300,300,'#d8201c',.08); lay=Image.new('L',(300,300),0); text(ImageDraw.Draw(lay),(150,150),'福','reg',176,255); lay=lay.rotate(-45+180,resample=Image.BICUBIC); im.paste(rgb('#ffd84a'),(0,0,300,300),lay); d=ImageDraw.Draw(im); d.rectangle((10,10,290,290),outline=rgb('#f2c23a'),width=6); c=np.array([0,.80,-D+.05]); k=.42; s.quad(c,(k*.707,k*.707,0),(-k*.707,k*.707,0),arr(im),4,4,w=260,ink=.8)
    im=canvas(620,110,'#1c1010',.1); text(ImageDraw.Draw(im),(310,56),'團 圓 廳','reg',84,rgb('#f7c94a')); s.quad((0,1.40,-D+.05),(.62,0,0),(0,.115,0),arr(im),4,1,w=420,ink=.7)
    # 窗外煙火
    im=canvas(300,300,'#101a40',.2); d=ImageDraw.Draw(im); g=np.random.default_rng(5)
    for q in range(4):
        x,y=g.uniform(50,250),g.uniform(50,200); cc=['#ff6a4a','#ffd84a','#7fe0ff','#ff8fd0'][q]; 
        for a in np.linspace(0,6.28,16): 
            r=g.uniform(30,54); d.line((x+np.cos(a)*10,y+np.sin(a)*10,x+np.cos(a)*r,y+np.sin(a)*r),fill=rgb(cc),width=4); d.ellipse((x+np.cos(a)*r-4,y+np.sin(a)*r-4,x+np.cos(a)*r+4,y+np.sin(a)*r+4),fill=rgb('#fff6d0'))
    for x in(-1.72,1.72): s.box((x,.72,-D+.03),(.86,1.1,.06),'#6a2a16'); s.quad((x,.72,-D+.07),(.37,0,0),(0,.49,0),arr(im),4,5,glow=.85,w=260)
    # 金桔樹
    for sx in(-1,1):
        x,z=sx*1.42,-2.5; s.lathe((x,FL,z),[(.15,0),(.20,.05),(.21,.28),(.18,.32),(.001,.28)],'#d8a53a',16); s.cyl((x,FL+.3,z),(x,FL+.7,z),.02,.018,'#5a3a1c',6); g=np.random.default_rng(8+sx)
        for i in range(16): p=g.normal(0,1,3); p/=np.linalg.norm(p); q=np.array([x,FL+.95,z])+p*[.24,.34,.24]*g.uniform(.5,1); s.ball(q,.12,['#2f7a3a','#3f8f44','#246a30'][i%3],nu=8,nv=6,ink=.6)
        for i in range(24): p=g.normal(0,1,3); p/=np.linalg.norm(p); p[2]=abs(p[2]); s.ball(np.array([x,FL+.95,z])+p*[.32,.42,.33],.032,'#ff9a1f',nu=7,nv=5,ink=.5,gloss=.4)
    for x in(-.62,.62): s.lantern((x,1.16,-1.9),.17,'春',cord=.8)
    s.light((-.62,1.0,-1.7),'#ffb060',1.2,1.0,False).light((.62,1.0,-1.7),'#ffb060',1.2,1.0,False).light((0,1.9,.2),'#ffe8c4',2.5,1.8).light((-1.72,.8,-2.7),'#9fb8ff',.5,.7,False)
    for (x,z) in((-.98,-1.75),(1.0,-1.8)): 
        s.table((x,FL,z),.44,.74,'#f2c84a',skirt=.40,seg=22,leg=False); dish_food(s,(x-.12,FL+.745,z+.1),.10,'fish',int(x*9)+30); dish_food(s,(x+.14,FL+.745,z),.09,'greens',int(x*9)+31); s.bottle((x+.02,FL+.745,z-.2),'#e8622a',txt='汽水')
        for k in range(4):
            a=k*1.57+.8; q=(x+np.cos(a)*.66,z+np.sin(a)*.6)
            if q[1]<-1.7 or abs(q[0])>.95: chair(s,(q[0],FL,q[1]),-90-np.degrees(a),'#a81814','#d9a53a')
    base_table(s,u8(fabric('#c4181c',512,512,4,.10,'#e0433a')),skirt=.34,n=3.)
    # 小火鍋、全雞、年糕、發糕
    x,z=-.345,.11; s.lathe((x,0,z),[(.05,0),(.06,.02),(.055,.03),(.095,.045),(.105,.085),(.100,.088),(.092,.066),(.001,.066)],'#d9a53a',20,gloss=.5); s.disc((x,.076,z),.094,'#e8a04a',18,2,ink=0,gloss=.5); s.lathe((x,.06,z),[(.034,0),(.030,.05),(.038,.09),(.026,.10),(.022,.095)],'#d9a53a',12); g=np.random.default_rng(3)
    for i in range(13): a=i*.483; s.ball((x+np.cos(a)*.064,.082,z+np.sin(a)*.064),.017,['#fff0dc','#f0714a','#3f8f3a','#f7e0b0'][i%4],(1,.6,1),7,5,ink=.45)
    x,z=.345,.11; s.plate((x,0,z),.105,rim='#c8322c'); s.ball((x,.055,z),.062,'#e8b04a',(1.0,.72,1.25),14,9,gloss=.5); s.ball((x-.03,.05,z+.055),.028,'#dca23e',(.8,.8,1.5),9,6); s.ball((x+.03,.05,z+.055),.028,'#dca23e',(.8,.8,1.5),9,6); s.ball((x,.085,z-.075),.022,'#e8b04a',nu=8,nv=6); s.ball((x,.108,z-.075),.012,'#d8322a',(.5,1,1.2),6,5)
    dish_food(s,(.55,0,.03),.085,'greens',5); s.plate((-.54,0,.03),.075); s.box((-.54,.03,.03),(.085,.035,.06),'#d9a35a'); s.box((-.535,.062,.03),(.075,.028,.055),'#c98a3e',R=(0,12,0)); s.bottle((.38,0,-.05),'#e8622a',txt='汽水'); s.glass((-.39,0,-.055),fill='#e8622a',foam=False); s.bowl((-.36,0,.27),.045); s.bowl((.37,0,.26),.045); sticks(s,(.28,0,.46),-.12,.21,'#b3201c'); return s
# ---------- 雙人對搶：從正上方看，兩邊對稱 ----------
@st('s0')
def s0():
    s=Set('s0'); fl=u8(plaid(fabric('#7a2418',640,640,3,.12),[('#d9a53a',.05,0,.45)],9)); s.quad((0,FL,.10),(2.2,0,0),(0,0,-2.2),fl,24,24,ink=0); s.amb=np.array([.50,.42,.40]); s.light((-.5,1.7,.5),'#fff0d0',2.0,1.5)
    o=dict(TB); TB.update(cz=.10,b=.52,a=.80); base_table(s,u8(fabric('#c4181c',512,512,4,.10,'#e0433a')),skirt=.34,n=3.); TB.update(o)
    for g in(1,-1):
        M=lambda x,z:(x*g,0,.10+(z-.10)*g)
        dish_food(s,M(-.36,.10),.105,['shrimp','greens'][g<0],7+g); dish_food(s,M(-.50,.33),.085,['clam','chicken'][g<0],5+g); s.bowl(M(.33,.36),.045); s.glass(M(.29,.24)); sticks(s,M(.385,.37),-.12,.21,'#b3201c'); s.bottle(M(.45,.24),['#2f7a3c','#8a4a1c'][g<0])
    for x in(-1.15,1.15):
        for z in(-.35,.55): s.stool((x,FL,z),'#c8261f')
    return s
if __name__=='__main__':
    for n in sys.argv[1:]: SETS[n]().finish()

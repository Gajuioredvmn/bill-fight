import sys; sys.path.insert(0,'/home/claude/w/art')
from setkit import *
from sets import dish_food,cup,register,cat,FL
def note(c1,c2,num,title,seed=1):
    """自己設計的鈔票：好客銀行，人像是阿嬤"""
    w,h=512,232; im=canvas(w,h,c1,.10,seed,c2); d=ImageDraw.Draw(im); L=rgb('#fbf3dc'); dk=tuple(int(v*.45) for v in rgb(c1)); d.rounded_rectangle((9,9,w-9,h-9),12,outline=L,width=5); d.rounded_rectangle((20,20,w-20,h-20),8,outline=dk,width=2)
    for i in range(46): x=30+i*10; d.arc((x-20,h-46,x+20,h-14),180,360,fill=dk,width=1)
    # 阿嬤人像
    cx,cy=372,112; d.ellipse((cx-86,cy-88,cx+86,cy+88),fill=tuple(int(a*.35+b*.65) for a,b in zip(rgb(c1),L)),outline=dk,width=3); 
    for k in range(15): a=np.pi*.88+k*(np.pi*1.24/14); x,y=cx+np.cos(a)*48,cy-6+np.sin(a)*50; d.ellipse((x-17,y-17,x+17,y+17),fill=L,outline=dk,width=3)
    d.ellipse((cx-42,cy-46,cx+42,cy+50),fill=(243,205,170),outline=dk,width=3); 
    for sx in(-1,1): d.ellipse((cx+sx*19-17,cy-16,cx+sx*19+17,cy+16),outline=dk,width=4); d.ellipse((cx+sx*19-4,cy-3,cx+sx*19+4,cy+5),fill=dk)
    d.arc((cx-16,cy+12,cx+16,cy+34),20,160,fill=(190,50,50),width=5); d.pieslice((cx-66,cy+44,cx+66,cy+150),180,360,fill=(196,40,48))
    text(d,(150,84),num,'dela',86,L,5,dk); text(d,(150,156),title,'reg',50,L,3,dk); text(d,(92,34),'好客銀行','reg',26,L); text(d,(260,204),'憑票即付','kai',22,L); return arr(im)
def bent(w,h,nx=8,ny=3,cv=.10,axis=0):
    P=[];U=[];T=[]
    for j in range(ny+1):
        for i in range(nx+1): a=(i/nx-.5)*2; b=(.5-j/ny)*2; P.append((a*w/2,b*h/2,-cv*w*(a*a-.33) if axis==0 else -cv*w*(b*b-.33))); U.append((i/nx,j/ny))
    for j in range(ny):
        for i in range(nx): p=j*(nx+1)+i; T+=[(p,p+nx+1,p+1),(p+1,p+nx+1,p+nx+2)]
    return np.array(P,'f8'),np.array(T),np.array(U,'f8')
s=Set('props'); s.amb=np.array([1.,1.,1.])
s.box((0,-5,0),(.01,.01,.01),'#000000')
NB=note('#3f6fc4','#6f9fe8','1000','壹仟圓',2); NR=note('#d8403c','#f08a6a','100','壹佰圓',3)
W_,H_=.176,.080
s.group('tray'); s.lathe((0,0,0),[(.085,0),(.10,.004),(.112,.016),(.108,.018),(.098,.007),(.001,.006)],'#2a1a1a',30,gloss=.5); s.lathe((0,0,0),[(.1125,.0155),(.110,.0185),(.1075,.0178)],'#d9a53a',30,gloss=.7,ink=.3)
im=canvas(120,210,'#fffdf4',.05); d=ImageDraw.Draw(im); text(d,(60,24),'帳單','reg',34,rgb('#2a1418')); [d.line((14,50+i*17,14+[74,60,84,66,78][i%5],50+i*17),fill=rgb('#6a5a58'),width=5) for i in range(6)]; [d.line((94,50+i*17,108,50+i*17),fill=rgb('#6a5a58'),width=5) for i in range(6)]; d.line((12,158,108,158),fill=rgb('#2a1418'),width=3); text(d,(60,182),'誰付？','reg',30,rgb('#d0201c'))
s.group('slip'); s.add((lambda n:(np.array([[(i-.5)*.086,.0015+.016*max(0,abs(j/n-.5)*2-.45)**1.6*2.2,(j/n-.5)*.150] for j in range(n+1) for i in(0,1)]),np.array([t for j in range(n) for t in((j*2,j*2+2,j*2+1),(j*2+1,j*2+2,j*2+3))]),np.array([[i,j/n] for j in range(n+1) for i in(0,1)],'f8')))(8),arr(im),w=150,ink=.7)
s.group('cashB'); s.add(bent(W_,H_),NB,w=360,ink=.8,noao=True)
s.group('cashR'); s.add(bent(W_,H_),NR,w=360,ink=.8,noao=True)
def stack(tex,band):
    s.box((0,0,0),(W_,H_,.030),'#efe6d2',front=tex,sub=1); s.quad((0,0,-.0151),(-W_/2,0,0),(0,H_/2,0),tex,1,1,w=200,ink=0); s.box((0,0,0),(.026,H_*1.04,.033),band,sub=1,ink=.6)
s.group('stackB'); stack(cv2.resize(NB,(256,116)),'#d8322a')
s.group('stackR'); stack(cv2.resize(NR,(256,116)),'#f2c23a')
s.group('env'); im=canvas(150,240,'#d8201c',.08); d=ImageDraw.Draw(im); d.rectangle((7,7,143,233),outline=rgb('#f2c23a'),width=5); d.ellipse((30,72,120,162),fill=rgb('#f7cf52')); text(d,(75,117),'福','reg',66,rgb('#b3140f')); d.polygon([(0,0),(150,0),(75,48)],fill=rgb('#b81813'),outline=rgb('#f2c23a')); s.box((0,0,0),(.088,.138,.010),'#c41c18',front=arr(im),sub=1,w=0); s.quad((0,0,-.0052),(-.044,0,0),(0,.069,0),arr(im),1,1,ink=0,w=110)
s.group('phone'); s.box((0,0,0),(.076,.152,.010),'#ff8fb4',sub=1); s.box((0,0,.0052),(.070,.144,.001),'#16121c',sub=1,ink=0); s.ball((.022,.055,-.007),.011,'#fff6d0',(1,1,.5),8,6,ink=.5); s.box((-.022,.080,0),(.014,.008,.006),'#ff8fb4',sub=1,ink=.5); s.wire([(-.022,.0845,0),(-.031,.100,0),(-.022,.119,0),(-.013,.100,0),(-.022,.0845,0)],.0032,'#4fc4c0',6,ink=.6); s.ball((-.022,.1315,0),.0130,'#ffd23f',nu=10,nv=7)
s.group('phoneS'); im=canvas(150,300,'#27c4d8',.10,3); d=ImageDraw.Draw(im); d.rounded_rectangle((20,60,130,170),18,fill=rgb('#ffffff')); text(d,(75,115),'嗶','reg',78,rgb('#1a8fa0')); text(d,(75,220),'付款','reg',44,rgb('#ffffff')); s.quad((0,0,.0062),(.033,0,0),(0,.069,0),arr(im),1,1,glow=1.,ink=0,w=130)
s.group('phoneP'); im=canvas(150,300,'#ff7fb0',.10,3); d=ImageDraw.Draw(im); d.ellipse((30,90,120,180),fill=rgb('#ffe0c8')); d.pieslice((22,70,128,170),180,360,fill=rgb('#c8622a')); d.ellipse((52,232,98,278),fill=rgb('#ffffff')); s.quad((0,0,.0062),(.033,0,0),(0,.069,0),arr(im),1,1,glow=1.,ink=0,w=130)
s.group('calc'); s.box((0,0,0),(.095,.145,.018),'#2f3a4a',sub=1); s.box((0,.050,.0095),(.080,.030,.002),'#bfe8b8',sub=1,glow=.6,ink=.3); [s.box((-.030+i*.020,.018-j*.020,.011),(.015,.014,.005),'#e8622a' if (i==3) else '#f1ecdc',sub=1,ink=.35) for i in range(4) for j in range(4)]
s.group('reader'); s.box((0,.035,0),(.10,.07,.085),'#f4efe2'); s.box((0,.080,-.006),(.092,.055,.012),'#2a2f3a',R=(-24,0,0)); im=canvas(128,72,'#2fc4b0',.06); text(ImageDraw.Draw(im),(64,36),'感應','reg',44,rgb('#ffffff')); s.quad((0,.0835,.0015),(.040,0,0),(0,.0215,-.0095),arr(im),1,1,glow=.8,ink=0,w=110)
s.group('mug'); s.glass((0,0,0),.034,.10); s.wire([(.034,.08,0),(.060,.075,0),(.060,.035,0),(.034,.028,0)],.006,'#cfe6ea',6,gloss=.6)
s.group('tea'); s.bowl((0,0,0),.030,h=.040); s.disc((0,.031,0),.025,'#b5763a',14,2,ink=0,gloss=.6)
s.group('wine'); s.lathe((0,0,0),[(.030,0),(.004,.008),(.004,.075),(.032,.105),(.037,.145),(.029,.175)],'#dfeef2',14,gloss=.8,ink=.6); s.lathe((0,0,0),[(.004,.078),(.030,.105),(.033,.128),(.001,.128)],'#8a1226',12,ink=.3)
s.group('sake'); s.bowl((0,0,0),.028,'#f4ead2','#2f4a7a',.034); s.disc((0,.027,0),.023,'#f7f0c8',14,2,ink=0,gloss=.7)
s.group('cupM'); cup(s,(0,-.075,0))
s.group('wallet'); s.box((0,0,0),(.115,.095,.016),'#6a3a1c',sub=1); s.box((0,.010,.009),(.10,.055,.003),'#8a5228',sub=1,ink=.4); s.quad((0,.052,0),(.045,0,0),(0,.012,0),cv2.resize(NR,(128,58)),1,1,ink=.4)
s.group('empty'); s.box((-.030,0,0),(.058,.085,.010),'#5a3a24',sub=1,R=(0,22,0)); s.box((.030,0,0),(.058,.085,.010),'#5a3a24',sub=1,R=(0,-22,0)); s.box((.030,.004,.008),(.044,.058,.002),'#e8dcc0',sub=1,R=(0,-22,0),ink=.3); s.ball((-.03,.02,.02),.006,'#8a8f7a',(1.4,.7,.7),7,5)
s.group('purse'); s.ball((0,0,0),.060,'#c8322c',(1.1,.85,.55),14,9,gloss=.4); s.wire([(-.05,.036,0),(-.02,.052,0),(.02,.052,0),(.05,.036,0)],.007,'#e8b23a',6,gloss=.8); s.ball((0,.062,0),.010,'#e8b23a',gloss=.8,nu=8,nv=6)
s.group('hanky'); h=u8(plaid(fabric('#f4efe6',128,128,2,.06),[('#5f8fc4',.12,0,.7),('#5f8fc4',.05,.5,.5)],3)); s.ball((0,0,0),.045,h,(1.15,.55,1),14,9); [s.add((np.array([[0,.02,0],[np.cos(a)*.07,.045,np.sin(a)*.07],[np.cos(a+.5)*.045,.012,np.sin(a+.5)*.045],[np.cos(a-.5)*.045,.012,np.sin(a-.5)*.045]]),np.array([(0,1,2),(0,3,1)]),np.array([[.5,.5],[.9,.5],[.7,.8],[.7,.2]])),h) for a in np.arange(4)*1.57+.78]
s.group('hankyO'); s.add((lambda n:(np.array([[(i/n-.5)*.18,.010+.022*(abs(i/n-.5)*2)**2+.022*(abs(j/n-.5)*2)**2+.004*np.sin(i*2.1+j*1.3),(j/n-.5)*.18] for j in range(n+1) for i in range(n+1)]),np.array([t for j in range(n) for i in range(n) for t in((j*(n+1)+i,(j+1)*(n+1)+i,j*(n+1)+i+1),(j*(n+1)+i+1,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1))]),np.array([[i/n,j/n] for j in range(n+1) for i in range(n+1)])))(8),h)
s.group('candy'); s.ball((0,0,0),.017,'#ff5a7a',nu=10,nv=7,gloss=.6); [s.add((np.array([[sg*.014,0,0],[sg*.036,.014,0],[sg*.036,-.014,.004]]),np.array([(0,1,2),(2,1,0)]),np.zeros((3,2))),'#ffd23f') for sg in(-1,1)]
s.group('leg'); s.ball((0,.0,0),.040,'#c9742e',(.95,1.25,.9),14,9,gloss=.5); s.cyl((0,-.035,0),(0,-.095,0),.010,.009,'#f7ead0',8); s.ball((-.007,-.098,0),.012,'#f7ead0',nu=8,nv=6); s.ball((.007,-.098,0),.012,'#f7ead0',nu=8,nv=6)
s.group('chop'); [s.wire([(k*.006,0,0),(k*.010,-.02,.22)],np.array([.0035,.0048]),'#a8381c',5,ink=.5) for k in(-1,1)]
s.group('dumpling'); s.ball((0,0,0),.030,'#fbeee0',(1,.8,1),12,8,gloss=.4); s.ball((0,.02,0),.010,'#ff7a3c',nu=8,nv=6)
import build as B_
def shades(kind,frame,lens,gl=.8):
    k=.0722/.62*1.0; k=.072; rx,ry,pw={'sq':(.44,.30,4.),'rd':(.36,.36,2.),'av':(.44,.38,2.4),'heart':(.42,.40,2.)}[kind]; 
    from kit import rim
    for sx in(-1,1):
        c=np.array([sx*.50*k,0,0]); n=26; a=np.arange(n)/n*2*np.pi; sg=lambda v:np.sign(v)*np.abs(v)**(2/pw); X,Y=rx*k*sg(np.cos(a)),ry*k*sg(np.sin(a))
        if kind=='heart': t=a; X=.026*np.sin(t)**3; Y=.0245*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/16+.002
        p=np.vstack([[c+[0,0,.006]],np.stack([c[0]+X,c[1]+Y,np.zeros(n)],1)]); s.add((p,np.array([(0,1+i,1+(i+1)%n) for i in range(n)]),np.zeros((n+1,2))),lens,gloss=gl,ink=.9); q=np.vstack([p[1:],p[1:2]]); s.wire(q,.0042,frame,6,gloss=.6,ink=.6)
        s.wire([(sx*(.50+rx)*k,.012,0),(sx*.088,.014,-.012),(sx*.094,.010,-.075),(sx*.090,-.004,-.12)],.0036,frame,5,ink=.5)
    s.wire([(-.10*k,.008,.002),(0,.013,.006),(.10*k,.008,.002)],.0042,frame,6,ink=.5)
s.group('sun0'); shades('av','#e0b040','#1a1216'); s.group('sun1'); shades('sq','#141014','#2a1a2a'); s.group('sun2'); shades('rd','#d8322a','#3a1a5a'); s.group('sun3'); shades('heart','#ff5a8a','#c8265a')
def treat(kind,seed): dish_food(s,(0,0,0),.085,kind,seed)
s.group('dish0'); treat('chicken',3); s.group('dish1'); treat('shrimp',4); s.group('dish2'); treat('tofu',5); s.group('dish3'); treat('greens',6)
s.group('wok'); s.lathe((0,0,0),[(.03,0),(.09,.018),(.15,.060),(.17,.10),(.165,.102),(.14,.064),(.08,.026),(.001,.012)],'#2a2628',24,gloss=.5); s.wire([(0,.085,.165),(0,.105,.24),(0,.11,.33)],np.array([.012,.013,.015]),'#7a4a26',7); 
s.group('ladle'); s.ball((0,0,0),.036,'#cfd4d6',(1,.45,1),12,7,gloss=.7); s.wire([(0,.01,.03),(0,.07,.12),(0,.10,.26)],.0062,'#cfd4d6',6,gloss=.6); s.cyl((0,.085,.20),(0,.105,.30),.010,.011,'#7a4a26',7)
s.group('knife'); s.box((0,.05,0),(.018,.12,.003),'#dfe4e6',sub=1,gloss=.7); s.box((0,-.045,0),(.016,.08,.008),'#6a2a1c',sub=1)
s.group('coin'); s.lathe((0,0,0),[(.019,-.002),(.020,0),(.019,.002),(.001,.002)],'#d9b25a',16,gloss=.7); s.disc((0,-.002,0),.019,'#c99a3a',16,1,ink=0)
s.group('candle'); s.lathe((0,0,0),[(.045,0),(.048,.006),(.020,.012),(.017,.022),(.026,.032),(.022,.034)],'#d9a53a',18,gloss=.6)
s.group('wax'); s.cyl((0,0,0),(0,1,0),.0125,.0125,'#fff4de',12,ink=.6)
s.group('flame'); s.ball((0,.018,0),.011,'#ffd23f',(.8,1.9,.8),10,8,glow=1.,ink=0); s.ball((0,.012,0),.006,'#fff6d0',(.8,1.5,.8),8,6,glow=1.,ink=0)
s.group('star'); a=np.arange(11)*np.pi/5; r_=np.where(np.arange(11)%2==0,.030,.013); P=np.vstack([[0,0,.008],np.stack([np.sin(a)*r_,np.cos(a)*r_,np.zeros(11)],1),[0,0,-.008]]); s.add((P,np.array([(0,1+i+1,1+i) for i in range(10)]+[(12,1+i,2+i) for i in range(10)]),np.zeros((13,2))),'#ffd23f',glow=.75,ink=1.)
s.group('drop'); s.lathe((0,0,0),[(.001,-.012),(.009,-.009),(.012,0),(.008,.010),(.003,.021),(.001,.026)],'#8fdcff',12,gloss=.8,glow=.35)
s.group('heart'); t=np.linspace(0,2*np.pi,25); X=.026*np.sin(t)**3; Y=.026*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/16; P=np.vstack([[0,0,.012],np.stack([X,Y,np.zeros(25)],1),[0,0,-.012]]); s.add((P,np.array([(0,2+i,1+i) for i in range(24)]+[(26,1+i,2+i) for i in range(24)]),np.zeros((27,2))),'#ff4f78',glow=.4)
s.group('anger'); [s.wire([(np.cos(q)*.010,np.sin(q)*.010,0),(np.cos(q+.30)*.022,np.sin(q+.30)*.022,0),(np.cos(q+.62)*.034,np.sin(q+.62)*.034,0)],np.array([.006,.0065,.003]),'#e8261f',5,glow=.3) for q in np.arange(4)*1.571+.4]
s.group('till'); s.box((0,.055,0),(.36,.11,.26),'#dcd6c6'); s.box((0,.155,-.05),(.34,.13,.13),'#3a4148',R=(-16,0,0)); s.box((0,.168,.022),(.27,.075,.004),'#7fe0a0',glow=.7,ink=.3,R=(-16,0,0))
s.group('drawer'); s.box((0,.040,.0),(.33,.075,.012),'#b8b0a0'); s.box((0,.012,-.09),(.32,.012,.18),'#4a4038'); [s.box((x,.03,-.09),(.006,.035,.17),'#6a6058',ink=.4) for x in(-.155,-.05,.05,.155)]; [s.quad((x,.024,-.09),(.044,0,0),(0,0,-.07),cv2.resize(NB if k%2 else NR,(128,58)),1,1,ink=.3) for k,x in enumerate((-.10,0,.10))]
s.group('shoe'); s.ball((0,.022,.02),.038,'#4a2a1a',(.8,.55,1.6),12,8,gloss=.5); s.ball((0,.04,-.025),.030,'#4a2a1a',(.85,.9,1.0),10,7); [s.wire([(-.016,.052-.004*k,.0+k*.016),(.016,.052-.004*k,.008+k*.016)],.0025,'#f4efe2',4,ink=.3) for k in range(3)]; s.wire([(0,.054,0),(.03,.066,.01),(.045,.045,.03)],.0025,'#f4efe2',4,ink=.3); s.wire([(0,.054,0),(-.03,.066,.015),(-.05,.04,.035)],.0025,'#f4efe2',4,ink=.3)
s.group('mic'); s.cyl((0,-.06,0),(0,.04,0),.012,.016,'#3a3a44',10); s.ball((0,.055,0),.022,'#b8bcc4',nu=10,nv=8,gloss=.5)
# ---- 九種玩法的道具 ----
# 掃碼立牌：正面朝她（-z），背面朝你
rq=np.random.default_rng(7); im=canvas(180,230,'#fffdf4',.04); d=ImageDraw.Draw(im); text(d,(90,24),'掃我付款','reg',30,rgb('#c8322c'))
for i in range(13):
    for j in range(13):
        if rq.random()<.5: d.rectangle((25+i*10,48+j*10,34+i*10,57+j*10),fill=rgb('#1a1016'))
for qx,qy in((25,48),(115,48),(25,138)): d.rectangle((qx,qy,qx+39,qy+39),fill=rgb('#1a1016')); d.rectangle((qx+6,qy+6,qx+33,qy+33),fill=rgb('#fffdf4')); d.rectangle((qx+12,qy+12,qx+27,qy+27),fill=rgb('#1a1016'))
text(d,(90,208),'好客支付','reg',30,rgb('#2f9d8f')); im2=canvas(180,230,'#2fae9c',.10); d=ImageDraw.Draw(im2); text(d,(90,70),'不要','reg',58,rgb('#fff6da')); text(d,(90,140),'掃','reg',84,rgb('#ffe14a')); d.rectangle((8,8,171,221),outline=rgb('#fff6da'),width=5)
s.group('qr'); s.box((0,.008,0),(.10,.016,.05),'#c89a5a'); s.box((0,.073,0),(.088,.114,.008),'#f4efe2'); s.quad((0,.073,-.0045),(-.041,0,0),(0,.054,0),arr(im),2,2,ink=0,w=150); s.quad((0,.073,.0045),(.041,0,0),(0,.054,0),arr(im2),2,2,ink=0,w=130)
# 餅乾盒＋蓋子、裡面的東西
im=canvas(320,64,'#1f4f9a',.12); d=ImageDraw.Draw(im)
for k in range(4): d.ellipse((12+k*80,8,68+k*80,56),fill=rgb('#f4e3b8')); text(d,(40+k*80,32),'餅'if k%2==0 else'乾','reg',30,rgb('#b3202c'))
s.group('tin'); s.lathe((0,0,0),[(.054,0),(.056,.003),(.056,.050)],arr(im),30,gloss=.5,w=300); s.lathe((0,0,0),[(.052,.050),(.052,.004),(.001,.004)],'#c9b27a',26,gloss=.3)
im=canvas(200,200,'#1f4f9a',.10); d=ImageDraw.Draw(im); d.ellipse((12,12,188,188),outline=rgb('#f2cf6a'),width=8); d.ellipse((34,34,166,166),fill=rgb('#f4e3b8')); text(d,(100,80),'好客','reg',50,rgb('#b3202c')); text(d,(100,128),'餅乾','reg',44,rgb('#1f4f9a'))
s.group('lid'); s.lathe((0,0,0),[(.0575,-.012),(.0585,-.004),(.0585,.002),(.055,.006)],'#2a62b8',30,gloss=.5); s.disc((0,.006,0),.055,arr(im),30,4,gloss=.5,ink=.4)
s.group('sew'); s.ball((0,.02,0),.026,'#d8322a',(1,.7,1),12,8); [s.wire([(np.cos(a)*.012,.035,np.sin(a)*.012),(np.cos(a)*.022,.058,np.sin(a)*.022)],.0012,'#dfe4ea',4,ink=.3) or s.ball((np.cos(a)*.022,.058,np.sin(a)*.022),.004,c,nu=6,nv=5,ink=.3) for a,c in((.3,'#ffd23f'),(1.6,'#3f8fd8'),(2.9,'#ff7ab0'),(4.4,'#5fd068'))]
s.group('btn'); [s.cyl((x,y,z),(x,y+.005,z),r,r,c,12,ink=.6) for x,y,z,r,c in((-.02,.006,.0,.012,'#e8b23a'),(.012,.006,.018,.010,'#d8322a'),(.018,.006,-.014,.013,'#3f7fc4'),(-.008,.011,-.02,.011,'#f4efe2'),(.0,.012,.004,.012,'#5f9a3f'))]
im=canvas(200,150,'#fffdf4',.05); d=ImageDraw.Draw(im); d.ellipse((60,30,140,110),fill=rgb('#ffd9b0'),outline=rgb('#d8322a'),width=5); [d.ellipse((52+i*13,16+abs(i-3.5)*5,76+i*13,40+abs(i-3.5)*5),outline=rgb('#8a8a9a'),width=5) for i in range(8)]; d.ellipse((74,56,96,78),outline=rgb('#2a62b8'),width=5); d.ellipse((104,56,126,78),outline=rgb('#2a62b8'),width=5); d.arc((82,76,118,100),10,170,fill=rgb('#d8322a'),width=5); d.line((100,110,100,146),fill=rgb('#d8322a'),width=6); d.polygon([(166,22),(172,38),(188,38),(176,48),(180,64),(166,54),(152,64),(156,48),(144,38),(160,38)],fill=rgb('#ffc52e')); d.line((10,140,60,134,110,142,190,136),fill=rgb('#5fae4a'),width=7)
s.group('draw'); s.quad((0,.004,0),(.060,0,0),(0,0,-.045),arr(im),4,3,ink=.6,w=170); s.G[-1]['P'][:,1]+=.010*(s.G[-1]['P'][:,0]/.06)**2
s.group('tooth'); s.ball((0,.016,0),.013,'#fffdf0',(1,.9,.8),10,8,gloss=.7); [s.ball((sx*.006,.005,0),.006,'#fffdf0',(.8,1.5,.8),7,6) for sx in(-1,1)]; s.lathe((0,0,0),[(.030,0),(.032,.003),(.001,.004)],'#f7b7c4',18)
im=canvas(180,120,'#2f7a4a',.10); d=ImageDraw.Draw(im); d.rectangle((8,8,171,111),outline=rgb('#f2cf6a'),width=4); text(d,(90,44),'存摺','reg',46,rgb('#f7e6b0')); text(d,(90,92),'給乖孫','kai',24,rgb('#f7e6b0'))
s.group('bank'); s.box((0,.008,0),(.100,.014,.066),'#f4efe2'); s.quad((0,.0156,0),(.050,0,0),(0,0,-.033),arr(im),1,1,ink=.5,w=150)
# 轉盤
im=canvas(256,256,'#f1e6cc',.10); d=ImageDraw.Draw(im); d.ellipse((6,6,250,250),outline=rgb('#d9a53a'),width=8); d.ellipse((74,74,182,182),outline=rgb('#d9a53a'),width=4)
for k in range(12): a=k*np.pi/6; d.line((128+np.cos(a)*60,128+np.sin(a)*60,128+np.cos(a)*112,128+np.sin(a)*112),fill=rgb('#e6cf9c'),width=4)
s.group('disc'); s.lathe((0,0,0),[(.09,0),(.09,.010),(.232,.012),(.235,.016),(.235,.021),(.230,.024)],'#c9973c',52,gloss=.6); s.disc((0,.024,0),.230,arr(im),52,6,gloss=.35)
# 林小姐的盤子
def food(k,n):
    s.group(k); r=.066; w='#fffaf0'
    if n=='steak':
        s.plate((0,0,0),r,w,'#c9a24a'); s.ball((0,.022,0),.040,'#6a2c1c',(1.1,.38,.8),12,7,gloss=.5); [s.wire([(-.03+q*.022,.036,-.02),(-.015+q*.022,.036,.02)],.0024,'#2a100a',4,ink=0) for q in range(3)]; [s.ball((.038+.009*(q%2),.016,-.025+q*.013),.009,['#3f8f3a','#f2c03a','#e8622a'][q%3],nu=7,nv=5,ink=.4) for q in range(4)]
    if n in('greens','shrimp','fish','clam'): dish_food(s,(0,0,0),r,n,9)
    if n=='soup': s.plate((0,0,0),r,w,'#c9a24a'); s.lathe((0,.004,0),[(.026,0),(.044,.012),(.050,.030),(.047,.031),(.040,.024),(.001,.024)],'#fffaf0',20,gloss=.4); s.disc((0,.030,0),.044,'#e8a04a',18,2,ink=0,gloss=.5); s.wire([(np.cos(t)*.018*t/6,.032,np.sin(t)*.018*t/6) for t in np.linspace(.5,8,16)],.0022,'#fff0d8',4,ink=0)
    if n=='pasta':
        s.plate((0,0,0),r,w,'#c9a24a'); g=np.random.default_rng(5)
        for q in range(16): a=g.uniform(0,6.28); t=np.linspace(0,4,9); s.wire(np.stack([np.cos(t+a)*(.034-.002*t)*g.uniform(.6,1),.012+.004*t+g.uniform(0,.006),np.sin(t+a)*(.034-.002*t)*g.uniform(.6,1)],1),.0042,['#f2cf7a','#e8bf62'][q%2],5,ink=.35)
        s.ball((0,.034,0),.018,'#c8322c',(1.1,.6,1),9,6,ink=.5); s.ball((.006,.046,.004),.007,'#3f8f3a',(1.5,.4,1),6,5)
    if n=='bread': s.plate((0,0,0),r,w,'#c9a24a'); [s.ball((x,.024,z),.026,'#d99a4a',(1.25,.7,.85),12,8,gloss=.3) for x,z in((-.018,-.014),(.022,.010),(-.012,.026))]
    if n=='cake':
        s.plate((0,0,0),r,w,'#e86a8a'); s.cyl((0,.008,0),(0,.044,0),.036,.036,'#fff3e0',20); s.cyl((0,.020,0),(0,.028,0),.0366,.0366,'#e86a8a',20,ink=0); s.ball((0,.054,0),.013,'#d8202c',(1,1.1,1),10,7,gloss=.6); [s.ball((np.cos(a)*.026,.047,np.sin(a)*.026),.007,'#ffffff',nu=7,nv=5,ink=.4) for a in np.arange(6)*1.047]
for i,n in enumerate(('steak','pasta','soup','greens','bread','shrimp','fish')): food('pl%d'%i,n)
food('cake','cake')
s.group('ribbon'); s.box((0,.0022,0),(1.10,.003,.016),'#d9a53a',gloss=.6,ink=.5)
# 空皮夾飛出來的蛾
s.group('moth'); s.ball((0,0,0),.0062,'#8a7256',(.8,.8,2.4),10,8); s.ball((0,.001,.016),.0052,'#6b563f',(1,1,1),8,6); [s.cyl((sg*.001,.003,.019),(sg*.007,.010,.030),.0007,.0004,'#4a3a2a',4,ink=0) for sg in(-1,1)]
s.group('mwing'); _w=np.array([[0,.0,.010],[.020,.0,.022],[.040,.0,.020],[.036,.0,.004],[.024,.0,-.002],[.030,.0,-.016],[.020,.0,-.026],[.004,.0,-.014]]); _t=np.array([(0,i,i+1) for i in range(1,7)]); s.add((np.vstack([_w+[0,.0006,0],_w-[0,.0006,0]]),np.vstack([_t,_t[:,::-1]+8]),np.zeros((16,2))),'#e2cfa4'); s.ball((.026,.0008,.012),.0042,'#7a5a34',(1,.25,1),10,4,ink=0); s.ball((.022,.0008,-.012),.0032,'#a8804a',(1,.25,1),10,4,ink=0)
# 腰以下：工讀生的圍裙＋長褲、阿姨的窄裙＋高跟鞋（座標：人物中心，接在腰的切口）
def ell(pr,tex,k,cz,n=26,**q): s.lathe((0,0,0),pr,tex,n,**q); P=s.G[-1]['P']; P[:,2]=P[:,2]*k+cz
def leg(x,y0,y1,r0,r1,col,cz): s.lathe((0,0,0),[(r1,y1),(r0,y0)],col,12); P=s.G[-1]['P']; P[:,0]+=x; P[:,2]+=cz
s.group('lgK'); ell([(.170,-.275),(.172,-.20),(.166,-.12),(.150,-.085)],u8(fabric('#2d6cb0',128,64,4,.16)),.80,.022)
for x in(-.078,.078): leg(x,-.18,-.455,.074,.056,'#2a2c3c',.018); s.ball((x,-.462,.045),.052,'#e8e2d4',(.95,.55,1.75),12,8); s.box((x,-.484,.045),(.092,.014,.165),'#b8322c',ink=.4)
s.group('lgY'); ell([(.150,-.40),(.182,-.28),(.200,-.16),(.186,-.075)],u8(fabric('#241418',128,64,4,.25,'#4a2028')),.68,.026)
for x in(-.062,.062): leg(x,-.38,-.55,.048,.030,'#e8b48c',.012); s.ball((x,-.552,.035),.036,'#c8142a',(.85,.55,1.7),12,8,gloss=.6); s.cyl((x,-.545,-.012),(x,-.585,-.018),.010,.006,'#c8142a',6)
s.finish(size=2048,rays=10)

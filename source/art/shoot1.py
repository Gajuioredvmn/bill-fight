from shots import *
S_=Sh(); W,H=864,1216; which=sys.argv[1].split(',') if len(sys.argv)>1 else None
def shot(n,who,cam,pose,lit=None,pos=None,yaw=0,extra=None,**k):
    if which and n not in which: return
    S_.clear(); o={}; 
    if pos: o['pos']=pos
    if yaw: o['yaw']=yaw
    i=S_.put(who,**o); S_.lit(**(lit or {})); S_.pose(i,**pose); 
    if extra: extra(i)
    S_.grab(n,W,H,*cam); print(n)
HOT=dict(k=[1.20,1.05,.86],m=[.88,.66,.62],s=[.44,.24,.40],r=[1.2,.70,.25]); COOL=dict(k=[1.16,1.08,.98],m=[.80,.72,.80],s=[.34,.32,.58],r=[.30,1.0,1.2])
P=lambda P,F,N,pose,pole=(1,-.7,0),prop=None,o=None:dict(P=list(P),F=list(F),N=list(N),pose=pose,pole=list(pole),prop=prop,o=o or {})
shot('p_ade','ade',([0,.40,1.0],[0,.30,-.3],42),dict(act='laugh',L=P([.125,.215,.06],[-.45,.55,.70],[-.35,-.25,.9],'wrap',prop='empty'),R=P([.150,.50,-.27],[-.55,.55,-.45],[-.85,-.3,-.35],'relax',(1,.1,.3)),face='shy',f2=dict(smile=1,teeth=.75,browSad=1,browUp=.5),lean=[.10,0,.06],head=[-.02,.10,.16],look=[-.3,0]),COOL)
shot('p_qi','qi',([.012,.36,1.0],[.012,.27,-.3],42),dict(act='pose',L=P([.188,.150,.0],[.03,.98,.18],[-.22,-.12,1],'wrap',(1,-.9,-.1),prop='phoneS'),R=P([.165,.40,-.13],[-.08,.95,.10],[-.2,.1,1],'v',(1,-.8,0)),face='kiss',f2=dict(smile=.7,blinkL=0),lean=[.16,0,-.04],head=[-.05,-.05,.16],look=[0,0]),dict(k=[1.16,1.1,1.05],m=[.95,.80,.86],s=[.62,.42,.66],r=[.4,1.1,1.3]))
shot('p_yi','yi',([0,.42,1.05],[-.02,.28,-.3],42),dict(act='talk',L=P([.20,.30,-.20],[-.05,.92,.35],[-.15,-.1,1],'open',(1,-.7,0)),R=P([.18,.10,-.16],[-.35,.35,.85],[-.1,.93,-.35],'fist',(1,-.4,-.2),prop='purse'),face='smug',f2=dict(smile=1,teeth=.3,browL=.9,squint=.1),lean=[.05,0,.04],head=[0,.75,.10],look=[.42,0]),HOT,yaw=-.75)
shot('p_jiu','jiu',([0,.40,1.02],[0,.28,-.3],42),dict(act='laugh',L=P([.150,.23,.12],[-.10,.45,.9],[0,-1,.5],'pinch',prop='env'),R=P([.150,.27,.08],[-.10,.55,.85],[0,-1,.6],'pinch',prop='env'),face='laugh',f2=dict(open=.75,teeth=.8),lean=[.26,0,.05],head=[-.10,0,-.10],look=[0,0]),dict(k=[1.2,1.08,.92],m=[.88,.70,.66],s=[.38,.32,.50],r=[.25,1.0,1.2]))
shot('p_lin','lin',([0,.46,.92],[0,.36,-.3],40),dict(act='cold',L=P([.125,.235,.0],[-.18,.82,.45],[-.10,-.35,.95],'wrap',prop='calc'),R=P([.205,.215,-.05],[-.38,.22,.90],[-.90,.02,-.36],'wrap',prop='wine'),face='cold',f2=dict(browL=1,smile=.25,squint=.25),lean=[.02,.10,0],head=[-.05,-.12,.06],look=[.05,0]),dict(d=[-1,.25,.35],k=[1.18,1.10,1.02],m=[.60,.52,.62],s=[.16,.12,.26],r=[1.3,.12,.22]))
shot('p_hao','hao',([0,.30,1.02],[0,.29,-.3],46),dict(act='flex',sun=0,L=P([.235,.36,-.10],[-.25,.95,.05],[-.75,-.2,.45],'wrap',(1,-.6,-.2),prop='stackB'),R=P([.075,.17,.0],[-.65,.25,.6],[-.3,.2,-.9],'fist',(1,-.6,.2)),face='yellhappy',f2=dict(browDown=.5,teeth=.9,open=.5),lean=[-.02,0,0],head=[-.06,0,.05],look=[0,0]),HOT)
shot('p_bo','bo',([0,.60,.62],[0,.535,-.3],33),dict(act='close',face='stern',f2=dict(browDown=.9,squint=.1),lean=[.10,0,0],head=[.07,0,0],look=[0,0]),dict(d=[-.95,.55,.40],k=[1.12,1.10,1.06],m=[.62,.60,.64],s=[.14,.13,.20],r=[1.2,1.15,1.0]))
shot('p_ma','ma',([0,.42,.98],[0,.27,-.3],42),dict(act='smile',L=P([.165,.150,.03],[.10,.85,.45],[-.1,-.4,.9],'wrap',prop='env'),R=P([.165,.150,.03],[.10,.85,.45],[-.1,-.4,.9],'wrap',prop='env'),face='gentle',f2=dict(smile=1,squint=.45),lean=[.12,0,0],head=[-.02,0,.10],look=[0,0]),dict(k=[1.2,1.08,.92],m=[.94,.74,.70],s=[.56,.32,.42],r=[1.3,.85,.35]))
shot('p_nv','nv',([0,.36,1.02],[0,.28,-.3],44),dict(act='ladle',L=P([.175,.255,-.03],[-.10,.90,.10],[-.75,.0,.45],'fist',(1,-.8,0),prop='ladle'),R=P([.205,.02,-.24],[-.75,-.25,.35],[-.45,.2,-.85],'palm',(1,.35,.25)),face='smug',f2=dict(browDown=.45,smile=.8,browL=.6),lean=[.04,-.06,.05],head=[-.02,.10,-.06],look=[0,0]),dict(d=[.2,-.35,.9],k=[1.24,1.0,.72],m=[.90,.60,.52],s=[.36,.20,.34],r=[1.3,.55,.15]))
shot('p_small','small',([0,.36,.98],[0,.24,-.3],42),dict(act='talk',L=P([.165,.22,.13],[.05,.80,.55],[0,-.7,.7],'pinch',prop='cashR'),R=P([.16,.02,-.1],[-.4,-.1,1],[0,-1,0],'fist'),face='grit',f2=dict(browDown=.5,smile=.3),lean=[.14,0,0],head=[-.05,0,0],look=[0,0]))
shot('p_kid','kid',([0,.40,.98],[0,.30,-.3],42),dict(act='talk',L=P([.08,.15,.02],[-.35,.5,.8],[-.1,-.3,.95],'wrap',prop='reader'),R=P([.10,.10,.0],[-.5,.2,.8],[-.1,.9,-.2],'palm'),face='sad',f2=dict(browSad=1,smile=.2),lean=[.05,0,0],head=[.05,0,.08],look=[0,0]))
print(S_.g.errs[:3]); S_.g.close()
from PIL import Image; import glob
F=sorted(glob.glob(OUT+'p_*.png')); o=Image.new('RGB',(300*6,422*((len(F)+5)//6)),(120,150,140))
for i,f in enumerate(F): im=Image.open(f).resize((300,422),Image.LANCZOS); o.paste(im,((i%6)*300,(i//6)*422),im)
o.save('/home/claude/w/t/p.jpg',quality=88)

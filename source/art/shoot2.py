from shots import *
S_=Sh(); P=lambda P,F,N,pose,pole=(1,-.7,0),prop=None,o=None:dict(P=list(P),F=list(F),N=list(N),pose=pose,pole=list(pole),prop=prop,o=o or {})
W0=dict(k=[1.2,1.07,.92],m=[.88,.72,.68],s=[.46,.32,.46],r=[.35,1.0,1.15])
what=sys.argv[1] if len(sys.argv)>1 else 'fist,head,item'
IDS=['ade','qi','yi','jiu','lin','hao','bo','ma','nv']
if 'fist' in what:
    # 拳頭：握著帳單條的手，從右邊伸進來
    for n in IDS+['small']:
        S_.clear(); i=S_.put(n); S_.lit(**W0); y=.30 if n not in('ma','small') else .30
        S_.pose(i,act='close',R=P([.47,.30,-.10],[1,.02,.14],[-.12,-.22,1],'fist',(.2,-1,-.1)),L=P([.16,-.2,-.2],[0,-1,0],[0,0,1],'relax'),face='calm',lean=[0,0,0])
        S_.grab('f_'+n,420,300,[-.455,.36,.70],[-.455,.305,-.08],21)
    S_.clear(); m=S_.ev("mine_()"); S_.lit(**W0)
    S_.ev("""()=>{const m=window.mines[0];m.root.position.set(0,-.24,.88);for(let k=0;k<40;k++){m.o('L',[.14,.30,.44],[-1,.06,.10],[-.05,-.35,1],'fist',[1,-.12,.1]);m.o('R',[.6,-.6,.9],[0,-1,-.1],[0,0,1],'relax');const r=m.rest;m.rest=()=>{};m.update(1/30);m.rest=r}return 1}""")
    S_.grab('f_me',420,300,[-.13,.33,1.17],[-.13,.30,.44],22)
    S_.ev("()=>{for(const m of window.mines)m.show(false)}")
if 'head' in what:
    FACE=dict(ade='smug',qi='happy',yi='happy',jiu='laugh',lin='cold',hao='smug',bo='stern',ma='gentle',nv='smug',kid='sad',small='happy')
    for n in IDS+['kid','small']:
        S_.clear(); i=S_.put(n); S_.lit(**W0); S_.pose(i,act='close',face=FACE[n],lean=[.04,0,0],head=[0,.18,.03],look=[.05,0],**(dict(sun=0) if n=='hao' else {}))
        c=S_.ev("()=>{const a=window.actors[0];const m=a.at('mouth',[0,0,0]),t=a.at('top',[0,0,0]),c=a.at('chin',[0,0,0]);return [m,t,c]}"); top,ch=c[1][1],c[2][1]; mid=(top+ch)/2; hh=(top-ch); S_.grab('h_'+n,360,360,[.0,mid+.02,c[0][2]+1.1],[0,mid,-.2],hh*1.75/1.25*57.3*.98)
if 'item' in what:
    S_.clear(); S_.lit(d=[-.4,.7,.7],**W0)
    IT=dict(empty=('empty',(.35,.25,0),.16),phone=('phoneS',(-.15,.45,.12),.22),tea=('tea',(.5,0,0),.10),env=('env',(-.15,.4,.12),.20),calc=('calc',(-.35,.45,.08),.20),stackR=('stackB',(-.6,.6,.2),.22),sake=('sake',(.45,0,0),.10),hanky=('hanky',(.7,.5,0),.17),cashB=('cashB',(-.25,.35,.10),.22),cashR=('cashR',(-.25,-.3,-.08),.22),coin=('coin',(1.2,.3,0),.06),chop=('dumpling',(.4,0,0),.09),purse=('purse',(.1,.4,0),.18),candy=('candy',(.2,.3,.5),.10),leg=('leg',(.2,.3,.9),.24),dish=('dish1',(.9,0,0),.26),mug=('mug',(.35,.5,0),.17),wok=('wok',(.8,.5,0),.55),till=('till',(.3,.5,0),.55),heart=('heart',(0,.3,.15),.09),sun=('sun0',(.1,.35,0),.26),reader=('reader',(.5,.4,0),.17))
    for k,(n,r,sz) in IT.items():
        S_.clear(); S_.add(n,[0,0,0],list(r)); 
        if n=='phoneS': pass
        cy=dict(tea=.02,sake=.017,mug=.05,till=.10,dish1=.02,wok=.06,reader=.05).get(n,0); S_.grab('i_'+k,300,300,[0,cy,1.4],[0,cy,0],sz/1.4*57.3*1.12)
print(S_.g.errs[:3]); S_.g.close()
import glob; F=sorted(glob.glob(OUT+'[fhi]_*.png')); o=Image.new('RGB',(180*12,180*((len(F)+11)//12)),(150,170,140))
for i,f in enumerate(F): im=Image.open(f); im.thumbnail((176,176)); o.paste(im,((i%12)*180,(i//12)*180),im)
o.save('/home/claude/w/t/q.jpg',quality=88); print(len(F))

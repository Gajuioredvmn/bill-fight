from shots import *
S_=Sh(); P=lambda P,F,N,pose,pole=(1,-.7,0),prop=None,o=None:dict(P=list(P),F=list(F),N=list(N),pose=pose,pole=list(pole),prop=prop,o=o or {})
S_.clear(); S_.lit(k=[1.22,1.07,.88],m=[.90,.68,.62],s=[.44,.25,.40],r=[.35,1.0,1.15],d=[-.25,.80,.65])
C=[('ma',(0,-.045,-.30),0,dict(act='knit',L=P([.075,.075,-.07],[-.12,-.10,1],[0,-1,-.1],'pinch',prop='cashR'),R=P([.085,.060,-.05],[-.05,-.12,1],[0,-1,-.12],'palm'),face='gentle',f2=dict(smile=1,browUp=.5),lean=[.34,0,0],head=[-.20,0,.10],look=[0,-.02])),
('yi',(-.43,-.24,-.40),.42,dict(act='ready',L=P([-.30,.205,.03],[.45,.10,.88],[.1,-.95,.15],'pinch',(.4,-.6,-.2),prop='cashR'),R=P([.50,.30,-.10],[.05,.8,.5],[0,-.4,.9],'open'),face='yell',f2=dict(browUp=.8,browDown=0,smile=.4),lean=[.30,.1,-.10],head=[-.14,-.05,.10],look=[.2,.05])),
('jiu',(.45,-.24,-.40),-.42,dict(act='ready',R=P([-.31,.205,.03],[.45,.10,.88],[.1,-.95,.15],'pinch',(.4,-.6,-.2),prop='env'),L=P([.52,.30,-.10],[.05,.8,.5],[0,-.4,.9],'fist'),face='laugh',f2=dict(open=.8,teeth=.9),lean=[.30,-.1,.10],head=[-.14,.05,-.10],look=[-.2,.05])),
('ade',(-.66,-.16,-.60),.50,dict(act='ready',L=P([-.62,.0,-.50],[0,-1,.2],[1,0,0],'relax'),R=P([.86,.45,-.7],[.1,.9,.3],[0,-.2,1],'open'),face='shy',f2=dict(open=.5,teeth=.8,browSad=.9,wide=.4),lean=[.26,.05,-.12],head=[-.06,-.05,.12],look=[.15,.12])),
('nv',(-.235,.03,-.92),.18,dict(act='ready',L=P([-.10,.43,-.50],[-.05,.60,.70],[-.1,-.6,.7],'fist',(1,-.6,-.2),prop='ladle'),R=P([.36,.42,-.55],[-.1,.7,.6],[0,-.5,.8],'open'),face='yell',lean=[.16,0,0],head=[-.04,0,0],look=[.05,.12])),
('hao',(.27,.02,-.95),-.18,dict(act='ready',sun=0,R=P([-.115,.50,-.50],[-.05,.60,.7],[-.1,-.6,.7],'wrap',(1,-.6,-.2),prop='stackB'),L=P([.40,.50,-.74],[-.1,.95,.2],[-.6,-.3,.5],'fist'),face='yellhappy',lean=[.16,0,0],head=[-.04,0,.04],look=[0,.1])),
('qi',(.76,-.10,-.58),-.50,dict(act='ready',R=P([-.58,.66,-.44],[.05,.90,.35],[0,-.35,.9],'wrap',(.5,-.8,-.2),prop='phoneS'),L=P([.95,.54,-.62],[-.05,.95,.2],[0,0,1],'v'),face='happy',f2=dict(open=.7,smile=1),lean=[.24,-.05,.12],head=[-.08,.05,-.12],look=[-.15,.1])),
('bo',(.015,.20,-1.42),0,dict(act='close',face='stern',lean=[.06,0,0],head=[.06,0,0],look=[0,.12])),
('lin',(-.52,.13,-1.36),.25,dict(act='ready',L=P([-.33,.66,-.98],[.05,.85,.45],[0,-.4,.9],'wrap',prop='calc'),R=P([.72,.1,-1.2],[0,-1,0],[0,0,1],'relax'),face='cold',f2=dict(browL=.9),lean=[.04,0,0],head=[.02,-.1,.05],look=[.1,.1])),
('kid',(.56,.13,-1.36),-.25,dict(act='ready',R=P([-.42,.05,-1.3],[0,-1,0],[0,0,1],'relax'),L=P([.74,.1,-1.2],[0,-1,0],[0,0,1],'relax'),face='sad',f2=dict(browSad=1,open=.35,wide=.5),lean=[.02,0,0],head=[0,.1,.06],look=[-.1,.1]))]
for n,p,y,o in C: i=S_.put(n,pos=list(p),yaw=y,sit=int(n in('ma','yi','jiu'))); S_.pose(i,**o)
S_.ev("table_(undefined,1.05)"); S_.add('dish1',[-.36,.0,.16],[0,.4,0],1.1); S_.add('dish0',[.37,.0,.12],[0,.4,0],1.1); S_.add('mug',[.47,0,-.02]); S_.add('tray',[0,0,.12]); S_.add('slip',[0,.010,.12],[0,.2,0])
m=S_.ev("mine_()")
S_.ev("""()=>{const m=window.mines[0];m.rest=()=>{};for(let k=0;k<60;k++){m.put('R','cashB');m.o('R',[.075,.085,.335],[-.22,-.22,-1],[0,-1,.22],'pinch',[1,-.35,.3]);m.o('L',[.185,.055,.36],[-.30,.05,-1],[0,-1,-.05],'spread',[1,-.35,.3]);m.update(1/30)}return 1}""")
S_.grab('group',1080,2340,[0,.68,1.20],[0,.40,-.42],80); S_.grab('groupw',1600,900,[-.28,.60,1.10],[-.32,.24,-.42],47)

# 所有人之間，手、手臂、手上的東西有沒有互穿
import pen; Q={}
N_=[c[0] for c in C]
for k in range(len(N_)+1):
    S_.ev("k=>{window.T_={G:{V:{a:k<window.actors.length?window.actors[k]:null,m:null}},St:window.St};window.__sent={};if(k>=window.actors.length)window.T_.G.V.a=window.mines[0]}",k); D=S_.ev(pen.DUMP); 
    for a,b in pen.parts(D).items(): Q[((N_+['我'])[k])+'/'+a[1:]]=b
K=list(Q); R=[]
for i,a in enumerate(K):
    for b in K[i+1:]:
        wa,wb=a.split('/')[0],b.split('/')[0]; A,B=Q[a],Q[b]
        if wa==wb and not (('手上' in a)!=('手上' in b) or ('L' in a and 'R' in b) or ('R' in a and 'L' in b) or ('頭' in a or '頭' in b) and ('手' in a or '手' in b)): continue
        if wa==wb and ('上臂' in a or '上臂' in b): continue
        if (A[0].min(0)>B[0].max(0)).any() or (B[0].min(0)>A[0].max(0)).any(): continue
        m=max(pen.inside(A[0],*B).max(),pen.inside(B[0],*A).max())*1000
        if m>3: R.append((round(m,1),a,b))
for r in sorted(R,reverse=True): print(*r)
print(S_.g.errs[:3]); S_.g.close()
a=Image.new('RGB',(1080+1600,1920),(150,60,40)); q=Image.open(OUT+'group.png'); a.paste(q,(0,0),q); q=Image.open(OUT+'groupw.png'); a.paste(q,(1080,0),q); a.resize((1340,960)).save('/home/claude/w/t/q.jpg',quality=90)

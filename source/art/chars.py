import sys; sys.path.insert(0,'/home/claude/w/art')
from kit import *; import skin
DEF={}
def deff(n):
    def w(f): DEF[n]=f; return f
    return w
def leopard(w=768,h=768,base='#d79a45',seed=4):
    r=np.random.default_rng(seed); im=np.zeros((h,w,3),'f4')+hexc(base); P=[]
    for i in range(5200):
        p=r.uniform(0,1,2)*[w,h]
        if all((abs(((p-q+[w/2,h/2])%[w,h])-[w/2,h/2])**2).sum()>25**2 for q in P[-900:]): P.append(p)
        if len(P)>620: break
    for p in P:
        R=r.uniform(8,13); a=r.uniform(0,6.28); 
        for ox in(-w,0,w):
            for oy in(-h,0,h):
                c=(int(p[0]+ox),int(p[1]+oy)); 
                if -30<c[0]<w+30 and -30<c[1]<h+30:
                    cv2.ellipse(im,c,(int(R*.8),int(R*.65)),np.degrees(a),0,360,hexc('#a4581f').tolist(),-1,cv2.LINE_AA)
                    for g in range(3): b=np.degrees(a)+g*120+r.uniform(-15,15); cv2.ellipse(im,c,(int(R),int(R*.85)),0,b,b+r.uniform(55,95),hexc('#2a130c').tolist(),int(r.integers(4,7)),cv2.LINE_AA)
    return (np.clip(im,0,1)*255).astype('u1')
@deff('yi')
def yi():
    c=dict(g=0,age=52,wt=.86,mus=.42,head=1.24,headw=1.06,hand=1.12,eyebig=.16,d={'head/head-fat-incr':.9,'head/head-round':.55,'cheek/lr-cheek-volume':.95,'cheek/lr-cheek-bones':.4,'nose/nose-scale-horiz':.55,'nose/nose-point-width':.6,'nose/nose-scale-vert':-.35,'mouth/mouth-scale-horiz':.55,'mouth/mouth-upperlip-height':.8,'mouth/mouth-lowerlip-height':.9,'mouth/mouth-lowerlip-volume':.8,'mouth/mouth-upperlip-volume':.7,'chin/chin-jaw-drop':.4,'chin/chin-width':.3,'neck/neck-double-incr':.9,'eyes/lr-eye-scale':.6,'eyes/lr-eye-corner2-up':.5,'chin/chin-height':-.35})
    s=Char(c); lp=leopard(); P,T,uv,Tu,W,M,hide=s.proxy('outfit_toigo_cut_out_dress',None); P,T,uv,Tu,W,M=fit.cut(P,T,uv,Tu,W,M,P[:,1]+.9); s.add('dress',P,T,uv,Tu,cv2.resize(np.tile(lp,(2,2,1)),(1024,1024)),W,M,width=760)
    def ex(c,q): 
        m=np.exp(-((q['x']-.52)**2+(q['y']-(q['my']+.33))**2)/.045**2); c=q['mix'](c,q['hexc']('#2a1410'),np.clip(m*1.6,0,1)); return c
    sk=skin.build(s,'skin_middleage_asian_female.jpg','#efb890',contrast=1.5,wr=1.1,lip='#c3122c',liph=.92,blush='#e8616a',blusha=.55,shadow='#2f7fa6',liner=.95,extra=ex)
    # 這件原本腰側是挖空的，補成同款豹紋
    fv=s.a['faceVerts'].reshape(-1,4).astype(int); r=s.a['regions']; y1=s.J['upperarm01.L____head'][1]-1.45; ok=(fv<13380).all(1)&(r[fv]!=255).all(1)&~np.isin(r[fv],(0,1,4,5,6)).any(1)&(s.V[fv][:,:,1].max(1)<y1)&(s.V[fv][:,:,1].min(1)>-1.0)&~(hide[fv].all(1)); ok|=(fv<13380).all(1)&(r[fv]!=255).all(1)&~np.isin(r[fv],(0,1,4,5,6)).any(1)&(s.V[fv][:,:,1].max(1)<y1+.62)&(s.V[fv][:,:,1].min(1)>y1-.4)&(np.abs(s.V[fv][:,:,0]).min(1)>.95)&~(hide[fv].all(1)); q=fv[ok]; print('腰側補丁',ok.sum(),np.unique(r[q]))
    T_=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]); V2=s.V+s.N*.05; ua=np.abs(np.arctan2(s.V[:,0],s.V[:,2])); y0=s.V[q][:,:,1].min(); uw=np.stack([np.clip((ua-.4)/2.4,0,1),np.clip((s.V[:,1]-y0)/4.4,0,1)],1); s.add('waist',V2,T_,uw,T_,cv2.resize(lp,(512,512)),s.W,{k:D for k,D in s.D.items()},width=380); fit.dress(s,m=.075)
    hd=hide.copy(); hd[np.unique(q)]=True; hide=hd
    s.body(hide,sk); eyes(s); mouth(s); lashes(s)
    brows(s,'#4a2418',[(.16,.42,.55),(.42,.56,.62),(.75,.60,.5),(1.05,.46,.22)],th=.07)
    curls(s,'#4d141b','#b8503c',n=170,r=.27,grow=1.06)
    return s
def arms_in(s,hide,t0=.86):
    r=s.a['regions']; A=s.J['lowerarm01.L____head']; B=s.J['wrist.L____head']; m=s.V*np.where(s.V[:,:1]<0,np.array([[-1,1,1]]),1); t=((m-A)@(B-A))/((B-A)@(B-A)); return hide|(r==4)|((r==5)&(t<t0))
def hsel(s,s0=None): return None
def shade_tex(col,hi,seed=1): return strands_tex(col,hi,96,192,seed)
@deff('ade')
def ade():
    s=Char(dict(g=1,age=33,wt=.34,mus=.42,head=1.22,headw=.93,headh=1.07,hand=1.1,eyebig=.22,d={'head/head-rectangular':.6,'chin/chin-height':.7,'chin/chin-prominent':.4,'nose/nose-scale-vert':.45,'nose/nose-point-width':.3,'nose/nose-curve':.5,'mouth/mouth-scale-horiz':.8,'ears/lr-ear-scale':.9,'ears/lr-ear-wing':.8,'eyes/lr-eye-corner2-down':.4,'eyes/lr-eye-scale':.5,'neck/neck-scale-vert':.4,'cheek/lr-cheek-bones':.4}))
    so=imread('outfit_male_casualsuit03_solid.jpg').astype('f4')/255; c=cv2.resize(fabric('#8fc3e8',512,512,4,.16,'#5f98cf'),so.shape[1::-1])*np.clip(so/so.mean()*.55+.45,0,1.1); c=stripes(c,'#e9f4fb',44,.16)
    m=wear(s,'outfit_male_casualsuit03',u8(c),width=640); hide=m[-1]
    def ex(c,q): return q['mul'](c,[.66,.70,.86],.30*q['ss'](.45,.95,q['mk']['bag']))
    sk=skin.build(s,'skin_young_asian_male.jpg','#edb88a',contrast=1.45,wr=1.2,beard=.34,nose=.05,extra=ex); s.body(hide,sk); eyes(s,'#2a1610',1.12,irisl='#6b4022'); mouth(s,tcol='#fbf4e6')
    brows(s,'#17100f',[(.15,.36,.75),(.45,.50,.95),(.80,.52,.85),(1.12,.36,.35)],th=.10)
    P,T,uv,Tu,W,M,h=s.proxy('hair_culturalibre_hair_05',None); e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); R=(P[T].mean(1)-e)/k; Q=(P-e)/k; P,T,uv,Tu,W,M=fit.cut(P,T,uv,Tu,W,M,np.maximum(Q[:,1]-.80-.07*np.sin(Q[:,0]*11+1),-Q[:,2]-1.02-.35*np.clip(.80-Q[:,1],0,1))); T,Tu=fit.dropsmall(P,T,Tu,14); s.add('hair',P,T,uv,Tu,strands_tex('#16121c','#46465e',256,256,3),W,M,width=300)
    ms=(m[0],vnorm(m[0],m[1])); y=s.J['neck01____head'][1]
    strip(s,'tie',[(.05,y-.35,.7),(.03,y-.55,.62),(-.02,y-1.1,.85),(-.05,y-1.9,1.05),(-.04,y-2.6,1.2),(0,y-3.0,.9),(0,y-3.2,.2)],.26,u8(stripes(fabric('#b3202c',64,192,2,.2),'#f0c04a',7,.2,False)),off=.10,mesh=ms,th=.30,width=70)
    q=strip(s,'tieknot',[(.05,y-.20,.7),(.05,y-.34,1.2),(.05,y-.48,.8)],.21,solid('#9a1622'),off=.13,mesh=ms,th=.6,width=8)
    nz=s.J['neck01____head'][2]
    for sx in(1,-1): fit.over(s,'cord'+str(sx),[(0,y+.42,nz-1.1),(sx*.42,y+.40,nz-.95),(sx*.82,y+.28,nz-.45),(sx*.98,y+.12,nz+.15),(sx*1.04,y-.35,nz+.9),(sx*.86,y-1.1,nz+1.5),(sx*.40,y-1.9,nz+1.6),(sx*.10,y-2.28,nz+1.6)],.05,solid('#1e8f6a'),off=.17,th=.5,width=6,ink=.5)
    a,b=front(s,0,y-2.62,.38,ms); card=np.zeros((96,72,3),'f4')+hexc('#fbf6ea'); card[:20]=hexc('#1e8f6a'); cv2.circle(card,(36,46),14,hexc('#d9a27a').tolist(),-1,cv2.LINE_AA); cv2.ellipse(card,(36,40),(15,10),0,180,360,hexc('#1a1418').tolist(),-1,cv2.LINE_AA); card[66:74,14:58]=hexc('#463a3a'); card[80:86,20:52]=hexc('#9a8f86')
    w,hh=.36,.48; Q=np.array([[-w,hh,0],[w,hh,0],[w,-hh,0],[-w,-hh,0],[-w,hh,-.05],[w,hh,-.05],[w,-hh,-.05],[-w,-hh,-.05]])+a; T=np.array([(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(3,7,6),(3,6,2),(1,2,6),(1,6,5),(0,4,7),(0,7,3)]); U=np.array([[0,0],[1,0],[1,1],[0,1],[0,0],[1,0],[1,1],[0,1]],'f8'); addg(s,'card',(Q,T,U),u8(card),bone='spine01',width=90)
    s.c['extra']=dict(card=(a*S).tolist()); return s
@deff('qi')
def qi():
    s=Char(dict(g=0,age=22,wt=.42,mus=.4,head=1.34,headw=1.03,hand=1.02,eyebig=.42,d={'head/head-round':.6,'cheek/lr-cheek-volume':.55,'eyes/lr-eye-scale':.8,'nose/nose-scale-vert':-.6,'nose/nose-scale-horiz':-.3,'nose/nose-base':.4,'mouth/mouth-scale-horiz':-.15,'mouth/mouth-lowerlip-volume':.5,'chin/chin-height':-.4,'chin/chin-width':-.4,'mouth/mouth-trans-up':.3}))
    kn=u8(np.clip(fabric('#ffc53d',512,512,6,.18,'#ff9f2e'),0,1)); m=wear(s,'outfit_male_casualsuit02',kn,push=.055,width=600,sel=lambda c,u:u[:,1]<.42+0*c[:,0] if 0 else np.ones(len(c),bool)); hide=arms_in(s,m[-1])
    sk=skin.build(s,'skin_young_asian_female.jpg','#f9cfae',contrast=1.25,wr=.6,lip='#ee5a66',liph=.75,blush='#ff7f7a',blusha=.62,liner=.75); s.body(hide,sk); eyes(s,'#3b1a10',1.28,irisl='#94532a'); mouth(s,tcol='#fff8ee'); lashes(s)
    brows(s,'#6a3a20',[(.16,.52,.6),(.45,.62,.7),(.78,.62,.6),(1.02,.50,.3)],th=.075)
    s.proxy('hair_toigo_blunt_bob_with_bangs',dyed('hair_toigo_blunt_bob_with_bangs_dye.png','#6b2c17','#e8893f',1.1),width=420,name='hair')
    G,L=glasses(s,.385,.385,.030,dz=.42,gap=.09,dy=-.05); addg(s,'gl',merge(G),solid('#d9356a'),bone='head',width=8,ink=.35)
    hood(s,u8(fabric('#ffb52e',128,128,5,.2)),.30,width=120); ch=s.lm()['chin'][1]; fit.hang(s,('hair',),ch+.35,.45); fit.hairclear(s,'hair',.12,ch+.2,blend=2.6,extra=('hood',)); y=s.J['neck01____head'][1]; ms=(m[0],vnorm(m[0],m[1]))
    for sx in(1,-1): strip(s,'str'+str(sx),[(sx*.32,y-.42,1),(sx*.36,y-.9,1),(sx*.34,y-1.5,1),(sx*.35,y-1.7,1.7)],.045,solid('#fff6e4'),off=.12,mesh=ms,th=.9,width=6,ink=.6)
    return s
@deff('jiu')
def jiu():
    s=Char(dict(g=1,age=57,wt=.90,mus=.5,head=1.22,headw=1.07,hand=1.2,eyebig=.14,d={'head/head-square':.4,'head/head-fat':.7,'cheek/lr-cheek-volume':.9,'nose/nose-scale-horiz':1.0,'nose/nose-point-width':1.0,'nose/nose-volume':.9,'nose/nose-flaring':.6,'neck/neck-double':1.0,'eyes/lr-eye-bag':1.0,'ears/lr-ear-scale':.7,'mouth/mouth-scale-horiz':.6,'mouth/mouth-lowerlip-volume':.7,'chin/chin-width':.6,'eyes/lr-eye-corner2-down':.6,'stomach/stomach-tone-decr':.8}))
    s.c['armskin']=.32; P,T,uv,Tu,W,M,hide=s.proxy('outfit_male_casualsuit05',None,push=.01); u=uv[Tu].mean(1); c=P[T].mean(1); so=imread('outfit_male_casualsuit05_solid.jpg').astype('f4')/255; ty=u[:,1]; tx=u[:,0]
    inner=((tx>.55)&(tx<.70)&(ty<.285))|((tx>.825)&(ty>.23)&(ty<.58))|((tx<.24)&(ty<.225)&(ty>.11)); jean=(ty>.54)&(tx<.60); inner|=((tx>.59)&(tx<.80)&(ty>.53)&(ty<.66)); inner&=~((np.abs(c[:,0])>.62)&(c[:,1]<s.J['neck01____head'][1]-.9))
    ok=~jean
    hw=hawaii(); hw2=np.tile(cv2.resize(u8(hw),(420,420)),(3,3,1))[:1024,:1024]; wt=u8(fabric('#f4efe2',128,128,2,.10)); A_=s.J['upperarm01.L____head'];B_=s.J['lowerarm01.L____head']; q_=P*np.where(P[:,:1]<0,np.array([[-1,1,1]]),1)-A_; ax_=(B_-A_); t_=(q_@ax_)/(ax_@ax_); d_=np.linalg.norm(q_-t_[:,None]*ax_,axis=1); f_=np.minimum(np.where(np.abs(P[:,0])>A_[0]+.35,(.70-t_)*3,1.),P[:,1]+.9)
    for nm_,g_,tx_,wd_ in(('shirt',ok&~inner,hw2,700),('inner',ok&inner,cv2.resize(wt,(256,256)),90)): s.add(nm_,*fit.cut(P,T[g_],uv,Tu[g_],W,M,f_)[:4],tx_,*fit.cut(P,T[g_],uv,Tu[g_],W,M,f_)[4:],width=wd_)
    fit.dress(s)
    for p_ in s.parts:  # 袖口往外張一點，手肘彎起來不會頂出來
        if p_['name'] in('shirt','inner'): Q_=p_['P']; m_=np.where(Q_[:,:1]<0,np.array([[-1,1,1]]),1); z_=Q_*m_-A_; tt=(z_@ax_)/(ax_@ax_); rd=z_-tt[:,None]*ax_; ff=np.clip((tt-.35)/.35,0,1)*(np.abs(Q_[:,0])>A_[0]+.35); p_['P']=Q_+rd*m_*(ff*.16)[:,None]
    r=s.a['regions']; e=s.J['lowerarm01.L____head']; fore=(r==5)|((r==4)&(np.abs(s.V[:,0])>abs(e[0])*.70)&(s.V[:,1]<e[1]+1.1)); hide=hide&~fore
    def ex(c,q): 
        c=q['mix'](c,q['hexc']('#e8503c'),.42*np.exp(-((q['ax']-.75)/.55)**2-((q['y']+.42)/.40)**2)*(q['z']>-1.2)); return q['mul'](c,[.5,.52,.8],.5*q['ss'](.4,.95,q['mk']['bag']))
    sk=skin.build(s,'skin_middleage_asian_male.jpg','#e59a6b',contrast=1.6,wr=1.6,beard=.30,nose=.55,extra=ex); s.body(hide,sk); eyes(s,'#2b1710',1.05,sclera='#f3dcc6'); mouth(s,tcol='#ead9b4')
    brows(s,'#2c201c',[(.16,.40,.9),(.48,.50,1.1),(.86,.46,1.0),(1.18,.28,.5)],th=.12)
    # 鬍子
    k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); G=[]
    for sx in(1,-1):
        Q=[];N=[]
        for x,yy in((.03,-1.02),(.20,-1.05),(.42,-1.12),(.62,-1.24),(.74,-1.38)): a,b=skinpt(s,x*sx,yy+.0); Q.append(a+b*.07*k); N.append(b)
        G.append(tube(np.array(Q),np.array([.085,.115,.11,.08,.03])*k,8,.6,np.array(N)))
    addg(s,'mus',merge(G),strands_tex('#2a1d1a','#6a4f44'),width=60,kn=6)
    # 兩側短髮＋幾根橫梳過去的頭髮
    P2,T2,uv2,Tu2,W2,M2,_=s.proxy('hair_short04',None); e0=(s.J['eye.L____head']+s.J['eye.R____head'])/2; R=(P2[T2].mean(1)-e0)/k; P2=P2+vnorm(P2,T2)*.05; q_=(P2-e0)/k; P2,T2,uv2,Tu2,W2,M2=fit.cut(P2,T2,uv2,Tu2,W2,M2,np.minimum(1.10-q_[:,1]-.55*np.clip(q_[:,2]+1.15,0,2)**1.3,np.maximum(np.minimum(q_[:,1]+.42+.10*np.sin(q_[:,2]*9),-q_[:,2]-.70-.30*np.clip(.55-q_[:,1],0,1.2)),-q_[:,2]-1.45))); s.add('side',P2,T2,uv2,Tu2,strands_tex('#241a18','#5a4640',128,128,2),W2,M2,width=130)
    G=[]; V=s.V[:13380]; er_=np.zeros(13380,bool); 
    for q in('ears/l-ear-scale-incr','ears/r-ear-scale-incr'): i_,d__=mh.target(q); i_=i_[(np.abs(d__).max(1)>1e-3)&(i_<13380)]; er_[i_]=1
    hv=V[(r[:13380]==0)&~er_]; ce=np.array([0,e0[1]+.55*k,e0[2]-1.25*k])
    for i in range(9):
        z=-.95+i*.24; Q=[]
        for j in range(12):
            a=np.radians(-4+j*(168/11)); d=np.array([np.cos(a),np.sin(a)*1.0,z*.55+.10*np.sin(a)]); d/=np.linalg.norm(d); pr=(hv-ce)@d; pp=hv-ce-np.outer(pr,d); m2=(np.linalg.norm(pp,axis=1)<.35)&(pr>0); rad=pr[m2].max() if m2.any() else 1.; Q.append(ce+d*(rad+.05))
        G.append(tube(np.array(Q),np.array([.05,.075,.085,.085,.08,.075,.07,.065,.055,.05,.035,.015])*k/1.0,6,.55,np.array(Q)-ce))
    addg(s,'comb',merge(G),strands_tex('#1c1412','#6b5248'),bone='head',width=60,ink=.7)
    return s
@deff('lin')
def lin():
    s=Char(dict(g=0,age=29,wt=.38,mus=.45,head=1.2,headw=.93,headh=1.03,hand=1.02,eyebig=.24,d={'head/head-oval':.7,'cheek/lr-cheek-bones':.8,'cheek/lr-cheek-inner':-.3,'nose/nose-scale-horiz':-.4,'nose/nose-scale-vert':.25,'nose/nose-hump':.2,'eyes/lr-eye-corner2-up':.9,'eyes/lr-eye-scale':.5,'mouth/mouth-lowerlip-volume':.7,'mouth/mouth-upperlip-volume':.5,'chin/chin-width':-.5,'chin/chin-height':.2,'neck/neck-scale-vert':.8,'neck/neck-scale-horiz':-.3}))
    dy=imread('outfit_toigo_female_double-breasted_suit_dye.jpg').astype('f4')/255; H,W=dy.shape[:2]; c=cv2.resize(fabric('#f3e9d8',512,512,3,.12,'#d9c3b4'),(W,H))*np.clip(dy/.88,0,1.06); inn=np.zeros((H,W),bool); inn[:int(.24*H),int(.42*W):]=1; c[inn]=(cv2.resize(fabric('#1d1a26',256,256,3,.2),(W,H)))[inn]
    m=wear(s,'outfit_toigo_female_double-breasted_suit',u8(c),width=640,arm=9); p_=s.parts[-1]; c_=p_['P'][p_['T']].mean(1); u_=p_['UV'][p_['Tu']].mean(1); b_=(u_[:,1]<.245)&(u_[:,0]>.415)&((np.abs(c_[:,0])>.95)&(np.linalg.norm(np.abs(c_)*[1,0,0]+c_*[0,1,1]-s.J['wrist.L____head'],axis=1)>1.2)); print('西裝上的黑塊',b_.sum()); cr=u8(fabric('#f3e9d8',64,64,3,.12,'#d9c3b4')); s.add('outfit_plain',p_['P'],p_['T'][b_],p_['UV'],p_['Tu'][b_],cr,p_['W'],p_['M'],width=64,tile=1); p_['T'],p_['Tu']=p_['T'][~b_],p_['Tu'][~b_]; hide=arms_in(s,m[-1])
    sk=skin.build(s,'skin_young_asian_female.jpg','#f6cfb4',contrast=1.4,wr=.7,lip='#b80f2a',liph=.95,blush='#e07a72',blusha=.30,shadow='#8a4a52',liner=1.0); s.body(hide,sk); eyes(s,'#1d1212',1.12,irisl='#5a3524'); mouth(s,tcol='#fffaf2'); lashes(s)
    brows(s,'#1a1216',[(.17,.42,.6),(.48,.58,.7),(.80,.66,.55),(1.12,.50,.2)],th=.07)
    s.proxy('hair_culturalibre_hair_01',dyed('hair_culturalibre_hair_01_dye.png','#0f0d18','#55557e',1.0),width=420,name='hair')
    ch=s.lm()['chin'][1]; fit.cutpart(s,'hair',lambda P:P[:,1]-(ch-.62-.10*np.clip(-P[:,2]+s.J['neck01____head'][2],0,1)+.05*np.sin(P[:,0]*17+P[:,2]*13))); fit.hairclear(s,'hair',.10,ch-.1,blend=4.); s.c['extra']=dict(); return s
@deff('hao')
def hao():
    s=Char(dict(g=1,age=43,wt=.72,mus=1.0,head=1.10,headw=1.06,hand=1.22,eyebig=.40,d={'head/head-square':1.0,'chin/chin-width':1.0,'chin/chin-prominent':.7,'chin/chin-bones':.6,'neck/neck-scale-horiz':1.0,'nose/nose-scale-horiz':.6,'nose/nose-point-width':.6,'cheek/lr-cheek-bones':.5,'mouth/mouth-scale-horiz':.5,'ears/lr-ear-scale':-.2,'eyes/lr-eye-scale':.6,'torso/torso-scale-horiz':.5,'torso/torso-muscle-pectoral':.7}))
    so=imread('outfit_male_casualsuit03_solid.jpg').astype('f4')/255; c=cv2.resize(np.tile(cv2.resize(dragon(),(512,512)),(2,2,1)),so.shape[1::-1])*np.clip(so/so.mean()*.35+.65,0,1.1); m=wear(s,'outfit_male_casualsuit03',u8(c),width=700); hide=m[-1]
    def ex(c,q): # 眉骨疤
        d=np.abs((q['x']-.62)*.9+(q['y']-.42)*.42); l=np.abs(-(q['x']-.62)*.42+(q['y']-.42)*.9); return q['mix'](c,q['hexc']('#c9705c'),np.clip((1-d/.035),0,1)*(l<.32))
    sk=skin.build(s,'skin_middleage_asian_male.jpg','#cf8a5a',contrast=1.65,wr=1.2,beard=.55,nose=.1,extra=ex); s.body(hide,sk); eyes(s,'#3a1a0e',1.34,irisl='#a86232'); mouth(s,tcol='#f3ead6')
    brows(s,'#120c0c',[(.14,.40,1.0),(.42,.56,1.25),(.76,.60,1.1),(1.04,.46,.5)],th=.14)
    # 平頭
    P,T,uv,Tu,W,M,h=s.proxy('hair_short04',None); e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); R=(P-e)/k; n=vnorm(P,T); top=np.clip((R[:,1]-1.0)/.5,0,1); P=P+n*(.06+.10*top[:,None]); yt=e[1]+k*1.78; P[:,1]=np.where(R[:,1]>1.0,P[:,1]*(1-top*.0)+0,P[:,1]); mx=P[:,1].max(); f=P[:,1]>mx-.30; P[f,1]=mx-.30+(P[f,1]-(mx-.30))*.25+.10; rr=paint.brush_noise(192,192,3,7,2,6000,1.57); q_=(P-e)/k; P,T,uv,Tu,W,M=fit.cut(P,T,uv,Tu,W,M,np.minimum(np.maximum(q_[:,1]-.05,-q_[:,2]-1.35),np.maximum(q_[:,1]-.9,-q_[:,2]-.7))); s.add('hair',P,T,uv,Tu,u8(hexc('#17120f')*(.6+rr[...,None]*1.3)),W,M,width=230)
    # 金項鍊
    y=s.J['neck01____head'][1]; ms=(m[0],vnorm(m[0],m[1])); V=np.vstack([m[0],s.V[:13380][~hide[:13380]]]); N=np.vstack([ms[1],s.N[:13380][~hide[:13380]]]); Q=[]
    for i in range(30):
        a=np.pi*2*i/30; x=np.sin(a)*1.02; b=np.cos(a)
        if b>-.15: p,_=front(s,x*(1 if b>.2 else .98),y+.10-(b+.15)*1.15,.12,(V,N)); 
        else: p=np.array([x*.98,y+.32-b*.10,s.J['neck01____head'][2]+b*.95])
        Q.append(p)
    G=[]
    for i in range(30): a,b=Q[i],Q[(i+1)%30]; d=(b-a); c=(a+b)/2; L=np.linalg.norm(d); d/=L; u=np.cross(d,[0,1,.2]); u/=np.linalg.norm(u); v=np.cross(d,u); w=u if i%2 else v; G.append(tube(np.array([c+d*L*.62*np.cos(t)+w*.10*np.sin(t) for t in np.linspace(0,2*np.pi,11)]),.052,6,cap=False))
    addg(s,'chain',merge(G),gold(32,32),bone='spine01',width=30,gloss=.9,ink=.5)
    return s
@deff('bo')
def bo():
    s=Char(dict(g=1,age=64,wt=.28,mus=.40,head=1.16,headw=.92,headh=1.09,hand=1.08,eyebig=.10,d={'head/head-rectangular':.9,'cheek/lr-cheek-volume':-.9,'cheek/lr-cheek-bones':1.0,'nose/nose-scale-vert':.7,'nose/nose-hump':.7,'nose/nose-scale-horiz':-.1,'mouth/mouth-angles':-.9,'mouth/mouth-scale-horiz':.2,'mouth/mouth-upperlip-height':-.5,'chin/chin-height':.5,'chin/chin-prominent':.5,'eyes/lr-eye-height2-decr':.5,'eyes/lr-eye-corner2-up':.3,'eyebrows/eyebrows-trans-forward':.8,'eyes/lr-eye-bag':.8,'neck/neck-scale-vert':.3}))
    t=imread('outfit_male_elegantsuit01.jpg'); t=cv2.resize(t,(1024,1024),interpolation=cv2.INTER_AREA).astype('f4')/255; g=t.max(2,keepdims=True); f=fabric('#2b3040',1024,1024,3,.22,'#4a5570'); c=np.where(g<.30,f*np.clip(g/.16*.6+.4,.5,1.2),t*1.0); c[int(.03*1024):int(.18*1024),int(.35*1024):int(.50*1024)]=np.where((g>.30)&(g<.62),t*[.8,.75,.9],c)[int(.03*1024):int(.18*1024),int(.35*1024):int(.50*1024)]
    m=wear(s,'outfit_male_elegantsuit01',u8(c),width=700,arm=9,cuff=1,sel=lambda c,u:~((u[:,1]>.44)&(u[:,0]>.70))); hide=arms_in(s,m[-1])
    sk=skin.build(s,'skin_old_asian_male.jpg','#e0a57c',contrast=1.75,wr=2.2,beard=.22,beardc='#8a9098',extra=lambda c,q:q['mul'](c,[.5,.5,.66],.55*q['ss'](.4,.95,q['mk']['bag']))); s.body(hide,sk); eyes(s,'#120d0e',1.0,irisl='#3d2a22',sclera='#efe6d8'); mouth(s,tcol='#e6d9bc')
    brows(s,'#8f9096',[(.13,.28,1.0),(.40,.44,1.2),(.74,.58,1.1),(1.04,.60,.5)],th=.12,hi='#e4e4e6')
    p_=s.parts[0]; p_['T'],p_['Tu']=fit.dropsmall(p_['P'],p_['T'],p_['Tu'],0,at=[s.J['wrist'+q+'____head'] for q in('.L','.R')],size=.4)
    s.proxy('hair_culturalibre_hair_02',dyed('hair_culturalibre_hair_02_dye.png','#5c6068','#dfe2e6',1.0,R=3),width=330,name='hair'); hcap(s,'#7d828a',push=-.0,tex=strands_tex('#5c6068','#dfe2e6',192,192,6),back=.60,top=1.5)
    k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); G=[]
    for sx in(1,-1):
        Q=[];N=[]
        for x,yy in((.03,-1.06),(.22,-1.08),(.44,-1.16),(.56,-1.26)): a,b=skinpt(s,x*sx,yy); Q.append(a+b*.11*k); N.append(b)
        G.append(tube(np.array(Q),np.array([.055,.075,.065,.035])*k,8,.95,np.array(N)))
    addg(s,'mus',merge(G),strands_tex('#7d8088','#dcdde0'),width=50,kn=6); return s
@deff('ma')
def ma():
    s=Char(dict(gumr=.12,g=0,age=88,wt=.50,mus=.15,head=1.34,headw=1.05,hand=1.05,eyebig=.10,height=.2,d={'head/head-round':.5,'cheek/lr-cheek-volume':.5,'cheek/lr-cheek-trans-down':1.0,'eyes/lr-eye-bag':1.0,'eyes/lr-eye-corner2-down':1.0,'mouth/mouth-upperlip-height':-.8,'mouth/mouth-scale-horiz':.35,'mouth/mouth-angles':.6,'nose/nose-scale-horiz':.55,'nose/nose-point-width':.6,'ears/lr-ear-lobe':.9,'ears/lr-ear-scale':.6,'chin/chin-prominent':.5,'chin/chin-height':-.3,'neck/neck-scale-vert':-.6,'mouth/mouth-laugh-lines':.8}))
    hk=hakka(); t=np.tile(cv2.resize(u8(hk),(512,512)),(2,2,1)); m=wear(s,'outfit_male_casualsuit02',t,push=.09,width=720,sel=lambda c,u:np.ones(len(c),bool)); hide=arms_in(s,m[-1])
    sk=skin.build(s,'skin_old_asian_female.jpg','#efbd98',contrast=1.7,wr=2.6,blush='#ef8a78',blusha=.45,extra=lambda c,q:q['mul'](c,[.5,.52,.72],.45*q['ss'](.4,.95,q['mk']['bag']))); s.body(hide,sk); eyes(s,'#2a1812',1.12,irisl='#6e4a30',sclera='#f6ecdd'); 
    mouth(s,tcol='#efe0bf',back=.10,tk=.92,gap=lambda c:~((np.abs(c[:,0]-.10)<.055)&(c[:,1]>-99)))
    brows(s,'#c9c6c4',[(.18,.40,.6),(.48,.50,.7),(.86,.42,.5),(1.10,.26,.2)],th=.075,hi='#ffffff')
    curls(s,'#b9b6ba','#ffffff',n=230,r=.205,grow=1.03,seed=5,lift=.4)
    G,L=glasses(s,.38,.35,.026,dz=.40,dy=-.10,gap=.08); addg(s,'gl',merge(G),gold(),bone='head',width=12,gloss=.8,ink=.35)
    y=s.J['neck01____head'][1]; ms=(m[0],vnorm(m[0],m[1])); c=s.J['neck01____head']; P=[]
    for i in range(28): a=np.pi+np.pi*2*i/28; b=np.cos(a); P.append([np.sin(a)*.76,y+.20-(.30*b if b>0 else .10*b),c[2]+b*.72+.05])
    fit.tuck(s,P,np.full(28,.20)); addg(s,'col',tube(np.array(P+P[:1]),.14,8,1.25,cap=False),u8(fabric('#5a2b74',64,64,3,.2)),width=60,cl=1)
    G=[]
    for i in range(4): 
        p,n=front(s,0,y-.55-i*.62,.12,ms); 
        for sx in(1,-1): G.append(tube(np.array([p+[sx*.02,0,0],p+[sx*.16,.05,-.01],p+[sx*.30,0,-.03],p+[sx*.16,-.05,-.01],p+[sx*.02,0,0]]),.032,6,cap=False))
        G.append(sphere(p+[0,0,.05],.075,9,6))
    addg(s,'knot',merge(G),solid('#f2c84a'),bone='spine01',width=8,ink=.6); 
    a,_,_=ringat(s,'lowerarm01.L','wrist.L',.93,.045); addg(s,'jring',torus(a,.075),solid('#43b27a'),bone='lowerarm02.L',width=8,gloss=.9,ink=.6); return s
def straps(s,x,y,w,col):
    z=s.J['neck01____head'][2]
    for sx in(1,-1): fit.over(s,'strap'+str(sx),[(sx*x,y-1.16,z+1.9),(sx*x*.96,y-.7,z+1.5),(sx*x*.86,y-.1,z+.9),(sx*x*.80,y+.24,z+.1),(sx*x*.66,y+.22,z-.6),(sx*x*.30,y+.10,z-1.1),(0,y+.06,z-1.2)],w,solid(col),off=.06,th=.35,extra=('apron',),width=8,ink=.6)
@deff('nv')
def nv():
    s=Char(dict(g=0,age=48,wt=.60,mus=.6,head=1.2,headw=1.0,hand=1.14,eyebig=.26,d={'head/head-round':.35,'cheek/lr-cheek-bones':.8,'nose/nose-scale-horiz':.3,'nose/nose-point-width':.3,'mouth/mouth-scale-horiz':.5,'mouth/mouth-lowerlip-volume':.5,'chin/chin-prominent':.15,'chin/chin-width':-.15,'cheek/lr-cheek-volume':.45,'eyes/lr-eye-bag':.5,'eyes/lr-eye-scale':.5,'eyes/lr-eye-corner2-up':.4}))
    m=wear(s,'outfit_male_casualsuit06',u8(fabric('#d8342c',256,256,5,.18,'#a81f22')),width=300); hide=m[-1]
    sk=skin.build(s,'skin_middleage_asian_female.jpg','#dc9a6c',contrast=1.6,wr=1.7,lip='#cf1f33',liph=.95,blush='#e8604c',blusha=.6,liner=.85,extra=lambda c,q:q['mul'](c,[.55,.56,.76],.42*q['ss'](.4,.95,q['mk']['bag']))); s.body(hide,sk); eyes(s,'#25130d',1.12,irisl='#6a3f22'); mouth(s,tcol='#f6ecd8'); lashes(s)
    brows(s,'#1d1312',[(.17,.42,.6),(.44,.57,.7),(.78,.62,.55),(1.06,.47,.2)],th=.07)
    s.proxy('hair_toigo_curled_under_bob',dyed('hair_toigo_curled_under_bob_dye.png','#1d1210','#7a4a38',1.05),width=420,name='hair')
    # 毛巾頭帶
    e=(s.J['eye.L____head']+s.J['eye.R____head'])/2; k=(s.J['eye.L____head'][0]-s.J['eye.R____head'][0]); hv=np.vstack([s.V[:13380][(s.a['regions'][:13380]==0)]]+[p['P'] for p in s.parts if p['name'] in('hair','cap')]); ce=np.array([0,e[1]+.98*k,e[2]-1.15*k]); Q=[]
    for i in range(30):
        a=2*np.pi*i/30; d=np.array([np.sin(a),.12+.16*np.cos(a),np.cos(a)]); d/=np.linalg.norm(d); pr=(hv-ce)@d; pp=hv-ce-np.outer(pr,d); q=(np.linalg.norm(pp,axis=1)<.22)&(pr>0); Q.append(ce+d*((pr[q].max() if q.any() else 1)+.05))
    Q=np.array(Q); N=Q-ce; addg(s,'towel',merge([tube(np.vstack([Q,Q[:1]]),.135,8,.42,np.vstack([N,N[:1]]),cap=False),sphere(Q[0]+[0,0,.05],.17,10,7,(1.0,.95,.7)),tube(np.array([Q[0]+[.02,.02,.08],Q[0]+[.22,.20,.10],Q[0]+[.36,.42,.02]]),np.array([.07,.11,.05]),7,.5),tube(np.array([Q[0]+[-.02,.02,.08],Q[0]+[-.22,.16,.10],Q[0]+[-.40,.30,.02]]),np.array([.07,.11,.05]),7,.5)]),u8(stripes(fabric('#f6f0e2',128,128,2,.12),'#3f7fb8',9,.22)),bone='head',width=200)
    ap=fabric('#e2a42c',300,360,4,.16,'#c07f18'); from PIL import Image,ImageDraw,ImageFont; im=Image.fromarray(u8(ap)[...,::-1]); D=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',74,index=3); D.ellipse((62,50,238,226),fill=(244,233,205)); D.text((150,138),'好客',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',72,index=3),fill=(176,30,32),anchor='mm'); D.text((150,268),'熱　炒',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',44,index=3),fill=(244,233,205),anchor='mm'); y=s.J['neck01____head'][1]; apron(s,m[:6],np.array(im)[...,::-1].copy(),-.8,y-1.05,1.72,off=.07,bib=.72,width=300)
    ms=(m[0],vnorm(m[0],m[1]))
    straps(s,1.05,y,.10,'#c98a1e'); ch=s.lm()['chin'][1]; fit.hang(s,('hair',),ch+.25,.6); fit.hairclear(s,'hair',.08,ch+.1,blend=2.4,extra=('strap1','strap-1'))
    sleeve(s,u8(plaid(fabric('#f1e7d2',128,128,2,.08),[('#c8323a',.34,0,.65),('#2d4f8a',.10,.55,.8)],4)),.10,.99,.075); return s
@deff('kid')
def kid():
    s=Char(dict(g=1,age=18,wt=.22,mus=.3,head=1.26,headw=.95,headh=1.04,hand=1.12,eyebig=.26,d={'head/head-oval':.5,'ears/lr-ear-scale':.7,'ears/lr-ear-wing':.7,'nose/nose-scale-vert':.2,'nose/nose-point-width':.3,'mouth/mouth-scale-horiz':-.1,'eyes/lr-eye-corner2-down':.8,'eyes/lr-eye-scale':.4,'neck/neck-scale-vert':.8,'chin/chin-height':.2,'chin/chin-prominent':-.4}))
    m=wear(s,'outfit_male_casualsuit06',u8(fabric('#f4f0e6',256,256,5,.10,'#d8dce6')),width=300); hide=m[-1]
    def ex(c,q):
        r=np.random.default_rng(4)
        for i in range(9): a,b=r.uniform(-.9,.9),r.uniform(-1.1,-.2); c=q['mix'](c,q['hexc']('#d8604e'),.55*np.exp(-((q['x']-a)**2+(q['y']-b)**2)/.035**2))
        return q['mul'](c,[.62,.6,.78],.45*q['ss'](.35,.9,q['mk']['bag']))
    sk=skin.build(s,'skin_young_asian_male.jpg','#f0c29a',contrast=1.3,wr=.8,extra=ex); s.body(hide,sk); eyes(s,'#2a1610',1.12,irisl='#7a4a2a'); mouth(s,tcol='#f8f0e0')
    brows(s,'#1c1414',[(.18,.40,.7),(.46,.44,.8),(.78,.38,.7),(1.02,.24,.35)],th=.085)
    s.proxy('hair_short02',dyed('hair_short02_dye.png','#1a1416','#584a52',1.0,R=3),width=360,name='hair'); hcap(s,'#1a1416',push=-.03,tex=strands_tex('#2a2125','#4d4048',192,192,6),back=.25)
    y=s.J['neck01____head'][1]; ap=fabric('#ffffff',200,240,4,.08); apron(s,m[:6],u8(ap*hexc('#2d6cb0')),-.8,y-1.0,1.5,off=.06,bib=.74,width=200); ms=(m[0],vnorm(m[0],m[1]))
    straps(s,.92,y,.09,'#2d6cb0')
    return s
@deff('small')
def small():
    s=Char(dict(g=.6,age=9,wt=.5,mus=.4,head=1.35,hand=1.1,eyebig=.35,d={'head/head-round':.5,'cheek/lr-cheek-volume':.5,'eyes/lr-eye-scale':.5}))
    m=wear(s,'outfit_male_casualsuit06',u8(stripes(fabric('#fbf6ea',256,256,5,.08),'#2f8fc4',16,.4,False)),width=300); hide=m[-1]
    sk=skin.build(s,'skin_young_asian_male.jpg','#f6cba4',contrast=1.2,wr=.5,blush='#ff8a78',blusha=.6); s.body(hide,sk); eyes(s,'#2a1610',1.25,irisl='#7a4a2a'); mouth(s,tcol='#fff8ee')
    brows(s,'#1c1414',[(.20,.44,.7),(.48,.52,.8),(.80,.46,.6)],th=.08); s.proxy('hair_short02',dyed('hair_short02_dye.png','#17120f','#4f4038',1.0,R=3),width=330,name='hair'); hcap(s,'#17120f',push=-.03,tex=strands_tex('#28201b','#463932',192,192,6),back=.25)
    return s
def armsof(cfg,skin_,tone,sleeve_,cuff_,watch=None,nail=None,base='outfit_male_casualsuit02'):
    s=Char(cfg); P,T,uv,Tu,W,M,hide=s.proxy(base,None,push=.05); x=np.abs(P[T].mean(1)[:,0]); y=P[T].mean(1)[:,1]; ok=(x>1.55)&(y>1.2); J_=s.J; A_=J_['lowerarm01.L____head']; B_=J_['wrist.L____head']; m_=P[T].mean(1)*np.where(P[T].mean(1)[:,:1]<0,np.array([[-1,1,1]]),1); ok&=((m_-A_)@(B_-A_)/((B_-A_)@(B_-A_)))<.93; s.add('sl',P,T[ok],uv,Tu[ok],sleeve_,W,M,width=620); r=s.a['regions']; h=hide|(~np.isin(r,(5,6)))
    s.body(h,skin.build(s,skin_,tone,contrast=1.35,wr=1.0)); s.parts=[p for p in s.parts if p['name'] in('hand','trunk','sl')]
    for q in s.parts:
        if q['name']=='hand': q['width']=900
    for sd in('.L','.R'): a_,_,_=ringat(s,'lowerarm01'+sd,'wrist'+sd,.92,.07); addg(s,'cuff'+sd,torus(a_,.13,8),cuff_,bone=None,width=160,kn=4,only=(r==5))
    if watch: a_,_,_=ringat(s,'lowerarm01.L','wrist.L',.965,.02); addg(s,'watch',torus(a_,.06,6),solid(watch),bone='lowerarm02.L',width=8,gloss=.6)
    for p in s.parts: p['M']={}
    return s
@deff('me')
def me(): return armsof(dict(g=1,age=29,wt=.42,mus=.55,hand=1.16,head=1.),'skin_young_asian_male.jpg','#f2bd92',u8(knit('#d8262c')),u8(knit('#b81a22',128,64,16)))
@deff('mef')
def mef(): return armsof(dict(g=0,age=27,wt=.40,mus=.45,hand=1.10,head=1.),'skin_young_asian_female.jpg','#f8cdae',u8(knit('#1f86a0')),u8(knit('#14657c',128,64,16)))
if __name__=='__main__':
    import cv2
    for n in sys.argv[1:]:
        t=time.time(); s=DEF[n](); s.finish(n); print('總共 %.0f 秒'%(time.time()-t))

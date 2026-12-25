# 小樂團：撥弦、手風琴、嗩吶、二胡、鋼琴、鼓…全部自己合成
import numpy as np, scipy.signal as ss, functools, zlib
SR=44100
def rs(k): return np.random.default_rng(zlib.crc32(str(k).encode()))
def hz(m): return 440*2**((m-69)/12)
def t_(d): return np.arange(int(d*SR))/SR
def adsr(n,a,d,s,r,hold):
    t=np.arange(n)/SR; e=np.where(t<a,t/max(a,1e-4),s+(1-s)*np.exp(-(t-a)/max(d,1e-4))); k=np.clip((t-hold)/max(r,1e-4),0,1); return e*(1-k)**2
def bp(x,lo,hi,o=2): return ss.sosfilt(ss.butter(o,[lo/(SR/2),min(.98,hi/(SR/2))],'band',output='sos'),x)
def lp(x,f,o=2): return ss.sosfilt(ss.butter(o,min(.98,f/(SR/2)),output='sos'),x)
def hp(x,f,o=2): return ss.sosfilt(ss.butter(o,f/(SR/2),'high',output='sos'),x)
def peak(x,f,g,q=1.):
    A=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); b=[1+al*A,-2*np.cos(w),1-al*A]; a=[1+al/A,-2*np.cos(w),1-al/A]; return ss.lfilter(np.array(b)/a[0],np.array(a)/a[0],x)
def saw(ph): 
    return 2*(ph%1)-1
def osc(f,n,kind='saw',ph0=0.):
    f=np.broadcast_to(f,(n,)); dt=f/SR; ph=(np.cumsum(dt)+ph0)%1
    def blep(p):
        o=np.zeros(n); m=p<dt; x=p[m]/dt[m]; o[m]=x+x-x*x-1; m=p>1-dt; x=(p[m]-1)/dt[m]; o[m]=x*x+x+x+1; return o
    if kind=='saw': return 2*ph-1-blep(ph)
    if kind=='sq': return np.where(ph<.5,1.,-1.)+blep(ph)-blep((ph+.5)%1)
    if kind=='tri': return 4*np.abs(ph-.5)-1
    return np.sin(2*np.pi*ph)
def ks(m,d,damp=.5,g=.996,bright=1.,pick=.13,seed=0):
    f=hz(m); N=SR/f; Ni=int(N-damp); fr=N-damp-Ni; n=int(d*SR); r=rs((m,seed)); ex=np.zeros(n); L=Ni+1; b=r.uniform(-1,1,L); b=lp(np.concatenate([b,b]),min(16000,2600*bright+f*4),1)[L:]; k=max(1,int(pick*L)); b=b-np.roll(b,k); ex[:min(n,L)]=b[:min(n,L)]
    a=np.zeros(Ni+3); a[0]=1; a[Ni]-=g*(1-damp)*(1-fr); a[Ni+1]-=g*((1-damp)*fr+damp*(1-fr)); a[Ni+2]-=g*damp*fr; y=ss.lfilter([1],a,ex); return y/np.abs(y).max()
@functools.lru_cache(4000)
def note(inst,m,d,v=1.0):
    f=hz(m); d=round(d,3)
    if inst=='gz':  # 古箏／三味線
        y=ks(m,d+1.2,.35,.9975,1.6,.10); t=np.arange(len(y))/SR; y=peak(y,1800,4)*np.exp(-t*1.1); return y*np.clip((d+1.2-t)/.2,0,1)
    if inst=='sh': y=ks(m,min(d+.35,1.2),.5,.990,1.8,.08); t=np.arange(len(y))/SR; y=peak(np.tanh(y*1.6),1100,6,1.2)*np.exp(-t*4.); return y
    if inst=='gt':  # 吉他
        y=ks(m,d+.5,.5,.9965,.8,.2); t=np.arange(len(y))/SR; y=peak(y,220,3)*np.exp(-t*1.4); return y*np.clip((d+.4-t)/.25,0,1)
    if inst=='eg':  # 電吉他（抖音）
        y=ks(m,d+.4,.5,.998,1.1,.12); t=np.arange(len(y))/SR; y=np.tanh(y*2.2)*.7; y=peak(y,2300,5)*(1+.35*np.sin(2*np.pi*6.2*t))/1.2; return y*np.clip((d+.25-t)/.15,0,1)
    if inst=='dg':  # 破音吉他
        n=int((d+.12)*SR); y=sum(osc(hz(m+q)*(1+c),n) for q in(0,7,12) for c in(-.0025,.003)); y=np.tanh(y*1.6); y=lp(hp(y,110),4200,3); e=adsr(n,.004,.4,.8,.08,d); return y*e*.6
    if inst=='bs':  # 低音提琴
        y=ks(m,d+.25,.5,.9965,.35,.3); t=np.arange(len(y))/SR; y=lp(y,900)*np.exp(-t*1.6)+.5*np.sin(2*np.pi*f*t)*np.exp(-t*2.4); return y*np.clip((d+.12-t)/.1,0,1)
    if inst=='sb':  # 合成低音
        n=int((d+.06)*SR); y=osc(f,n)+.7*osc(f*.5,n,'sq'); y=lp(y,380+f*3,2); return np.tanh(y*1.3)*adsr(n,.004,.25,.7,.05,d)*.8
    if inst=='ac':  # 手風琴
        n=int((d+.09)*SR); t=np.arange(n)/SR; y=sum(osc(f*(1+c)*o,n,'saw',ph)*g for c,o,g,ph in((-.0032,1,1,.1),(.0,1,.8,.4),(.0035,1,1,.7),(.001,2,.45,.2))); y=peak(peak(lp(y,5200,2),900,5,1.),2600,4,1.2); return y*adsr(n,.022,.3,.85,.07,d)*(1+.06*np.sin(2*np.pi*5.5*t))*.3
    if inst=='sx':  # 薩克斯風味主奏
        n=int((d+.10)*SR); t=np.arange(n)/SR; vib=1+.010*np.sin(2*np.pi*5.4*t)*np.clip((t-.16)/.2,0,1)-.045*np.exp(-t/.022); y=osc(f*vib,n)*.8+osc(f*vib,n,'sq')*.35; br=bp(rs(m).normal(0,1,n),900,5000)*.05; y=peak(peak(lp(y+br,min(5200,1400+f*4),2),620,6,1.2),1500,5,1.4); return y*adsr(n,.028,.3,.82,.08,d)*.42
    if inst=='su':  # 嗩吶
        n=int((d+.06)*SR); t=np.arange(n)/SR; vib=1+.013*np.sin(2*np.pi*6.1*t)*np.clip((t-.08)/.1,0,1)-.06*np.exp(-t/.018); p=osc(f*vib,n,'saw')-osc(f*vib,n,'saw',.18); y=peak(peak(peak(hp(p,300),1150,9,1.6),2700,10,2.),4300,5,2.); return np.tanh(y*.5)*adsr(n,.010,.2,.9,.05,d)*.42
    if inst=='er':  # 二胡
        n=int((d+.14)*SR); t=np.arange(n)/SR; vib=1+.012*np.sin(2*np.pi*5.8*t)*np.clip((t-.12)/.18,0,1)-.03*np.exp(-t/.05); y=osc(f*vib,n)+bp(rs(m).normal(0,1,n),2000,7000)*.06; y=peak(peak(peak(lp(y,6500),480,5,2),1250,7,2.4),2900,6,2); return y*adsr(n,.05,.4,.88,.12,d)*.30
    if inst=='br':  # 銅管
        n=int((d+.10)*SR); t=np.arange(n)/SR; y=sum(osc(f*(1+c)*(1-.02*np.exp(-t/.03)),n,'saw',p) for c,p in((-.003,.1),(.002,.5),(.004,.8))); e=adsr(n,.02,.18,.72,.09,d); y1=lp(y,700,2); y2=lp(y,3600,2); k=np.clip(e*1.1,0,1)**1.5; return (y1*(1-k)+y2*k)*e*.30
    if inst=='st':  # 弦樂
        n=int((d+.35)*SR); y=sum(osc(f*(1+c),n,'saw',p) for c,p in((-.004,.1),(-.001,.37),(.002,.6),(.005,.9))); return lp(hp(y,160),2600,2)*adsr(n,.10,.5,.9,.32,d)*.16
    if inst=='ss':  # 弦樂短弓
        n=int((min(d,.16)+.14)*SR); y=sum(osc(f*(1+c),n,'saw',p) for c,p in((-.004,.1),(.0,.37),(.004,.6))); return lp(hp(y,180),3400,2)*adsr(n,.012,.07,.35,.12,min(d,.16))*.34
    if inst=='mb':  # 木琴
        t=t_(.9); return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*18)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*.8
    if inst=='bx':  # 音樂盒
        t=t_(1.9); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5)+.22*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*11))*.6
    if inst=='pn':  # 鋼琴
        dd=d+.5; t=t_(dd); y=sum(np.sin(2*np.pi*f*k*np.sqrt(1+.00035*k*k)*t+k)*np.exp(-t*(1.1+.55*k*(f/260)**.4))/k**1.25 for k in range(1,14) if f*k<15000); y+=bp(rs(m).normal(0,1,len(t)),400,2500)*np.exp(-t*90)*.4; return y*np.clip((d+.28-t)/.22,0,1)*.5
    if inst=='wh':  # 口哨
        n=int((d+.12)*SR); t=np.arange(n)/SR; vib=1+.010*np.sin(2*np.pi*5.6*t)*np.clip((t-.2)/.2,0,1)-.05*np.exp(-t/.05); return (osc(f*vib,n,'sin')+.05*osc(f*2*vib,n,'sin')+bp(rs(m).normal(0,1,n),f*.8,f*1.3)*.10)*adsr(n,.05,.3,.9,.11,d)*.5
    if inst=='sk':  # 尺八
        n=int((d+.2)*SR); t=np.arange(n)/SR; vib=1+.011*np.sin(2*np.pi*4.6*t)*np.clip((t-.25)/.3,0,1)-.07*np.exp(-t/.06); y=osc(f*vib,n,'sin')+.35*osc(f*2*vib,n,'sin')+.12*osc(f*3*vib,n,'sin')+bp(rs(m).normal(0,1,n),f*.9,f*4)*(.25+.6*np.exp(-t/.05)); return y*adsr(n,.06,.4,.85,.18,d)*.34
    if inst=='cp':  # 八位元
        n=int((d*.9+.02)*SR); ph=(np.cumsum(np.full(n,f/SR)))%1; return np.where(ph<.25,1.,-1.)*adsr(n,.002,.12,.55,.02,d*.85)*.28
    if inst=='sy':  # 亮合成
        n=int((d+.12)*SR); y=sum(osc(f*(1+c),n,'saw',p) for c,p in((-.007,.1),(-.003,.3),(.0,.5),(.004,.7),(.008,.9))); return hp(lp(y,5200),200)*adsr(n,.006,.22,.6,.10,d)*.17
    if inst=='tb':  # 低音號
        n=int((d*.7+.08)*SR); y=osc(f,n)+.5*osc(f,n,'tri'); return lp(y,520,2)*adsr(n,.018,.12,.65,.06,d*.7)*.8
    raise KeyError(inst)
@functools.lru_cache(200)
def drum(k,v=0):
    r=rs((k,v)); 
    if k=='k': t=t_(.34); return np.sin(2*np.pi*(48*t+ (150-48)*.028*(1-np.exp(-t/.028))))*np.exp(-t*10)*1.0+bp(r.normal(0,1,len(t)),1500,5000)*np.exp(-t*300)*.25
    if k=='s': t=t_(.26); return (np.sin(2*np.pi*190*t)*np.exp(-t*26)*.55+hp(r.normal(0,1,len(t)),1400)*np.exp(-t*19)*.42)
    if k=='rim': t=t_(.08); return bp(r.normal(0,1,len(t)),1500,4200)*np.exp(-t*85)*1.4+np.sin(2*np.pi*820*t)*np.exp(-t*70)*.5
    if k=='h': t=t_(.07); return hp(r.normal(0,1,len(t)),7200,3)*np.exp(-t*65)*.42
    if k=='o': t=t_(.32); return hp(r.normal(0,1,len(t)),6500,3)*np.exp(-t*10)*.34
    if k=='c': t=t_(1.8); return (hp(r.normal(0,1,len(t)),3800,2)*np.exp(-t*2.6)*.36+sum(np.sin(2*np.pi*q*t) for q in(3120,4230,5380,6120))*np.exp(-t*3)*.02)
    if k=='cl': t=t_(.24); e=sum(np.exp(-np.maximum(0,t-o)*70)*(t>=o) for o in(0,.011,.023))*.4+np.exp(-np.maximum(0,t-.03)*20)*(t>=.03)*.6; return bp(r.normal(0,1,len(t)),900,3600)*e*.75
    if k=='wb': t=t_(.14); f=(880,1180)[v%2]; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.6*t))*np.exp(-t*42)*.6
    if k=='ta': t=t_(.8); f=(62,84,110)[v%3]; return np.tanh((np.sin(2*np.pi*(f*t+f*.9*.03*(1-np.exp(-t/.03))))*np.exp(-t*6)+bp(r.normal(0,1,len(t)),200,1400)*np.exp(-t*45)*.7)*1.4)*.85
    if k=='tk': t=t_(.12); return bp(r.normal(0,1,len(t)),600,2600)*np.exp(-t*55)*1.3
    if k=='cy': t=t_(.34); return (sum(np.sin(2*np.pi*q*t+q) for q in(1870,2510,3190,4270,5020))*.12+hp(r.normal(0,1,len(t)),4000)*.5)*np.exp(-t*(9 if v else 22))*.55  # 鈸
    if k=='go': t=t_(3.2); f=(118,196)[v%2]; return sum(np.sin(2*np.pi*f*q*t*(1+.004*np.exp(-t*2)))*np.exp(-t*(.9+.45*i))/(1+.35*i) for i,q in enumerate((1,1.52,2.03,2.71,3.37,4.16,5.2)))*np.clip(t/.012,0,1)*.32
    if k=='sg': t=t_(.6); f=720*(1-.16*np.exp(-t/.05))+ (60 if v else 0); return sum(np.sin(2*np.pi*np.cumsum(f)/SR*q)*np.exp(-t*(6+3*i)) for i,q in enumerate((1,1.48,2.31)))*.26  # 小鑼
    if k=='tm': t=t_(.4); f=(98,130,170)[v%3]; return np.sin(2*np.pi*(f*t+f*.5*.03*(1-np.exp(-t/.03))))*np.exp(-t*10)*.8
    if k=='tr': t=t_(.16); return hp(r.normal(0,1,len(t)),5200)*np.exp(-t*24)*(1+np.sin(2*np.pi*46*t))*.24
    if k=='cb': t=t_(.22); return (osc(562,len(t),'sq')+osc(845,len(t),'sq'))*np.exp(-t*20)*.16
    if k=='tp': t=t_(1.4); f=(65.4,73.4,87.3,98)[v%4]; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*2)+.3*np.sin(2*np.pi*f*1.99*t)*np.exp(-t*3))*np.exp(-t*3.2)*.8+bp(r.normal(0,1,len(t)),100,700)*np.exp(-t*30)*.4
    raise KeyError(k)
SC=dict(maj=[0,2,4,5,7,9,11])
def deg(s,key):  # 簡譜字：3 5' 6, 1# 4b
    n=int(s[0]); m=key+[0,2,4,5,7,9,11][n-1]
    for c in s[1:]: m+={"'":12,',':-12,'#':1,'b':-1}.get(c,0)
    return m
class Song:
    def __init__(s,bpm,bars,key=60,swing=0.,beats=4,tail=3.): s.b=60/bpm; s.beats=beats; s.bars=bars; s.key=key; s.sw=swing; s.L=bars*beats*s.b; s.n=int((s.L+tail)*SR); s.bus={}; s.dur=int(s.L*SR)
    def at(s,bt):  # 拍 → 秒（八分音搖擺）
        i=np.floor(bt); f=bt-i; 
        if s.sw and abs(f-.5)<.01: f=.5+s.sw
        return (i+f)*s.b
    def put(s,bus,x,bt,g=1.,pan=0.,hum=.004):
        if bus not in s.bus: s.bus[bus]=np.zeros((2,s.n))
        o=int((s.at(bt)+ (rs((bus,bt,len(x))).uniform(-hum,hum) if hum else 0))*SR); o=max(0,o); k=min(len(x),s.n-o)
        if k<=0: return
        a=(pan+1)*np.pi/4; s.bus[bus][0,o:o+k]+=x[:k]*g*np.cos(a)*1.414; s.bus[bus][1,o:o+k]+=x[:k]*g*np.sin(a)*1.414
    def mel(s,bus,inst,txt,bar=0,step=.5,g=1.,pan=0.,tr=0,leg=.95,orn=None,oct2=None):
        bt=bar*s.beats; ev=[]
        for tok in txt.replace('|',' ').split():
            sub=tok.strip('()').split(',,') if tok[0]=='(' else [tok]
            for q in sub:
                d=step/len(sub)
                if q=='-': 
                    if ev: ev[-1][1]+=d
                elif q=='0': ev.append([bt,d,None])
                else: ev.append([bt,d,q])
                bt+=d
        for b,d,q in ev:
            if q is None: continue
            m=deg(q,s.key)+tr; dd=d*s.b*leg; s.put(bus,note(inst,m,dd),b,g,pan)
            if oct2: s.put(bus,note(oct2,m+12,dd),b,g*.45,pan)
            if orn and d>=1 : s.put(bus,note(inst,m+2,.05),b-.06,g*.5,pan)
        return bt/s.beats
    def chords(s,bus,inst,seq,pat,bar=0,g=1.,pan=0.,oc=0,d=.4,spread=0):
        """seq: 每小節一個和弦（根音級數+m/7）；pat: [(拍,長)]"""
        for i,c in enumerate(seq):
            cs=c.split('/')
            for bt,dd in pat:
                k=cs[int(bt/(s.beats/len(cs)))%len(cs)] if len(cs)>1 else cs[0]
                for j,m in enumerate(tri(k,s.key+oc)): s.put(bus,note(inst,m,dd*s.b),(bar+i)*s.beats+bt+j*spread,g,pan+(j-1)*.18)
    def bass(s,bus,inst,seq,pat,bar=0,g=1.,oc=-24):
        for i,c in enumerate(seq):
            cs=c.split('/')
            for bt,dd,w in pat:
                k=cs[int(bt/(s.beats/len(cs)))%len(cs)] if len(cs)>1 else cs[0]; R=tri(k,s.key+oc); m={'r':R[0],'5':R[0]+7 if R[0]+7<s.key+oc+12 else R[0]-5,'3':R[1],'8':R[0]+12,'l':R[0]-1,'2':R[0]+2}[w]; s.put(bus,note(inst,m,dd*s.b),(bar+i)*s.beats+bt,g)
    def dr(s,bus,kit,bars,bar=0,g=1.):
        """kit: {'k':'x...x...'} 每格十六分"""
        for i in range(bars):
            for name,pt in kit.items():
                k,*r=name.split('_'); L=len(pt)
                for j,c in enumerate(pt):
                    if c=='.': continue
                    a={'x':1.,'o':.7,'-':.42,'X':1.25}[c]; v=int(r[0]) if r else 0; pn=float(r[1]) if len(r)>1 else {'h':.25,'o':.3,'c':-.3,'cl':.1,'wb':-.35,'tr':.4,'cy':-.25,'sg':.3,'cb':-.4}.get(k,0); s.put(bus,drum(k,v),(bar+i)*s.beats+j*s.beats/L,g*a,pn,.003)
    def mix(s,lv,rev=(1.4,.22),send=None,drive=1.0,loud=-15.5):
        """lv: {bus:(音量,殘響送量)}；回繞尾巴做成無縫循環"""
        dry=np.zeros((2,s.n)); wet=np.zeros((2,s.n))
        for b,x in s.bus.items(): g,r=lv.get(b,(1,.2)); dry+=x*g; wet+=x*g*r
        r=rs('rv'); L=int(rev[0]*1.6*SR); t=np.arange(L)/SR; ir=np.stack([lp(hp(r.normal(0,1,L),220),6200)*np.exp(-t*6.9/rev[0])*np.clip(t/.012,0,1) for _ in(0,1)]); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); w=np.stack([ss.oaconvolve(wet[c],ir[c])[:s.n] for c in(0,1)])
        o=dry+w*rev[1]*4; z=o[:,:s.dur].copy(); e=o[:,s.dur:]; z[:,:e.shape[1]]+=e[:,:z.shape[1]]
        z=hp(z,32); rms=np.sqrt((z**2).mean()); z=z*(10**(loud/20)/rms); 
        # 壓一下
        env=ss.lfilter([1-np.exp(-1/(SR*.08))],[1,-np.exp(-1/(SR*.08))],np.abs(np.concatenate([z[:,-SR//2:],z],1)).max(0))[SR//2:]; th=.30; g=np.where(env>th,(th/np.maximum(env,1e-6))**.45,1); z=np.tanh(z*g*1.12*drive)/1.0; return z*(.92/np.abs(z).max()) if np.abs(z).max()>.92 else z
CH={'1':(0,4,7),'2m':(2,5,9),'3m':(4,7,11),'4':(5,9,12),'5':(7,11,14),'6m':(9,12,16),'5m':(7,10,14),'3':(4,8,11),'7b':(10,14,17),'1m':(0,3,7),'4m':(5,8,12),'2':(2,6,9),'6':(9,13,16),'57':(7,11,17),'37':(4,8,14),'67':(9,13,19),'27':(2,6,12),'7o':(11,14,17),'6b':(8,12,15),'3b':(3,7,10),'s5':(7,12,14),'p1':(0,7,12),'p6':(9,16,21),'p5':(7,14,19),'p4':(5,12,17),'p2':(2,9,14),'p3':(4,11,16)}
def tri(c,key): return [key+q for q in CH[c]]
def save(name,z,L=None,kbps=96):
    import soundfile as sf,subprocess,os,json; f='/tmp/_%s.wav'%name; a=int(.15*SR); e=np.concatenate([z[:,-a:],z,z[:,:2*a]],1); sf.write(f,e.T,SR,subtype='PCM_16'); o='/home/claude/w/dist/a/m_%s.mp3'%name; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-codec:a','libmp3lame','-b:a',f'{kbps}k',o],check=True); j='/home/claude/w/snd/music.json'; d=json.load(open(j)) if os.path.exists(j) else {}; d[name]=[.10,round(.10+z.shape[1]/SR,5)]; json.dump(d,open(j,'w')); print(name,round(z.shape[1]/SR,1),'秒',os.path.getsize(o)//1024,'KB',flush=True)

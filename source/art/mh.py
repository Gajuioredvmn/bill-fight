# MakeHuman（CC0）資料讀取與合成
import gzip,json,struct,os,re,glob,numpy as np
A='/home/claude/mh/npm/ara3d-data/package/assets/'
U='/home/claude/mh/mpfb/src/mpfb/data/targets/expression/units/'
def pack(f):
    b=gzip.decompress(open(f if f[0]=='/' else A+f,'rb').read()); n=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n]); o=8+n
    o=(o+3)//4*4 if False else o
    T={'Uint32Array':'<u4','Float32Array':'<f4','Uint8Array':'u1','Uint16Array':'<u2','Int16Array':'<i2'}
    out={}; tot=sum(1 for _ in h['arrays'])
    # 找資料起點：尾端對齊
    end=max(a['offset']+a['length']*np.dtype(T[a['type']]).itemsize for a in h['arrays']); base=len(b)-end
    base=o
    for a in h['arrays']: out[a['name']]=np.frombuffer(b,T[a['type']],a['length'],base+a['offset'])
    return h['meta'],out
_b=None
def base():
    global _b
    if _b is None: _b=pack('base.pack')
    return _b
_t=None
def targets():
    global _t
    if _t is None: _t=pack('targets.pack')
    return _t
_dec={}
def target(name):
    if name in _dec: return _dec[name]
    m,a=targets(); o,n,s=m['targets'][name]; idx=np.cumsum(a['idx'][o:o+n].astype(int))&65535; d=np.zeros((n,3))
    for k,c in enumerate('xyz'):
        v=a[c+'lo'][o:o+n].astype(np.int64)|(a[c+'hi'][o:o+n].astype(np.int64)<<8); d[:,k]=(np.cumsum(v)&65535).astype(np.uint16).view(np.int16)*s
    _dec[name]=(idx,d); return _dec[name]
def unit(name,eth='asian'):
    f=f'{U}{eth}/{name}.target.gz'; I=[];D=[]
    for l in gzip.open(f,'rt'):
        if l[0]=='#' or not l.strip(): continue
        p=l.split(); I.append(int(p[0])); D.append([float(x) for x in p[1:4]])
    return np.array(I),np.array(D)

def macro(g,age,mus,wt,asian=1.0,prop=.5,height=.5):
    """性別 g(0女1男) 年齡 age(歲) 肌肉 體重 0..1 → {目標:權重}"""
    if age<25: a=(age-1)/24 if age>=1 else 0; ch=max(0,min(1,(25-age)/13)) if age>=12 else 1; W={'child':ch,'young':1-ch,'old':0}
    else: o=min(1,(age-25)/65); W={'child':0,'young':1-o,'old':o}
    if age<12: W={'child':1,'young':0,'old':0}
    G={'female':1-g,'male':g}; M={'minmuscle':max(0,1-2*mus),'averagemuscle':1-abs(2*mus-1),'maxmuscle':max(0,2*mus-1)}; F={'minweight':max(0,1-2*wt),'averageweight':1-abs(2*wt-1),'maxweight':max(0,2*wt-1)}
    T={}
    for a,wa in W.items():
        for s,ws in G.items():
            if wa*ws<1e-4: continue
            T[f'macrodetails/asian-{s}-{a}']=wa*ws*asian
            if asian<1: T[f'macrodetails/caucasian-{s}-{a}']=wa*ws*(1-asian)
            for m,wm in M.items():
                for f,wf in F.items():
                    w=wa*ws*wm*wf
                    if w>1e-4: T[f'macrodetails/universal-{s}-{a}-{m}-{f}']=w
                    if w>1e-4 and abs(prop-.5)>.01:
                        n='ideal' if prop>.5 else 'uncommon'; T[f'macrodetails/proportions/{s}-{a}-{m}-{f}-{n}proportions']=w*abs(prop-.5)*2
                    if w>1e-4 and abs(height-.5)>.01:
                        n='max' if height>.5 else 'min'; T[f'macrodetails/height/{s}-{a}-{m}-{f}-{n}height']=w*abs(height-.5)*2
    return T
def apply(V,T):
    ms=targets()[0]['targets']; miss=[]
    for k,w in T.items():
        if k not in ms: miss.append(k); continue
        i,d=target(k); V[i]+=d*w
    if miss: print('缺',miss[:6])
    return V
def expand(D):
    """細部：l- r- 對稱自動展開；{'nose/nose-scale-horiz':.6} 正=incr/up/out… 負=decr/down/in"""
    ms=targets()[0]['targets']; T={}
    P=[('incr','decr'),('up','down'),('out','in'),('forward','backward'),('convex','concave'),('uncompress','compress')]
    for k,w in D.items():
        for pre in (['l-','r-'] if '/l-' not in k and '/r-' not in k and '/lr-' in k else ['']):
            q=k.replace('/lr-','/'+pre) if pre else k
            if q in ms: T[q]=T.get(q,0)+w; continue
            ok=False
            for a,b in P:
                if q+'-'+a in ms or q+'-'+b in ms:
                    n=q+'-'+(a if w>0 else b)
                    if n in ms: T[n]=T.get(n,0)+abs(w); ok=True; break
            if not ok: print('找不到',q)
    return T
def proxy(f,V):
    m,a=pack('proxies/'+f+'.pack'); R=a['refs'].reshape(-1,3).astype(int); W=a['weights'].reshape(-1,3); O=a['offsets'].reshape(-1,3).astype('f8')
    s=np.ones(3)
    if m.get('scale'):
        for k,q in enumerate(m['scale']):
            if q: i,j,d=q; s[k]=abs(V[int(i)][k]-V[int(j)][k])/d
    P=(V[R]*W[...,None]).sum(1)+O*s
    return m,a,P,R,W

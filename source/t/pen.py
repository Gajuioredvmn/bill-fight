# 用真的外形算穿模：每個部位的點，有沒有在別的部位裡面，插多深
import base64,numpy as np,igl,re
DUMP=r'''()=>{const V=T_.G.V,T=T_.St.T;if(!V||!V.a)return null;const v=new T.Vector3(),out={ch:{},pr:[]};const b64=a=>{const u=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
 const chr=(A,k)=>{if(!A||!A.c)return;let vis=1;for(let o=A.root;o;o=o.parent)if(!o.visible)vis=0;if(!vis)return;const m=A.c.mesh,g=m.geometry,n=g.attributes.position.count;A.root.updateMatrixWorld(true);window.__sent=window.__sent||{};const id=A.c.name;const P=new Float32Array(n*3);for(let i=0;i<n;i++){m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);P[i*3]=v.x;P[i*3+1]=v.y;P[i*3+2]=v.z}const o={id,P:b64(P)};if(!__sent[id]){__sent[id]=1;const si=g.attributes.skinIndex,sw=g.attributes.skinWeight,D=new Uint8Array(n);for(let i=0;i<n;i++){let b=0,w=0;for(let q=0;q<4;q++)if(sw.getComponent(i,q)>w){w=sw.getComponent(i,q);b=si.getComponent(i,q)}D[i]=b}o.D=b64(D);o.I=b64(new Uint32Array(g.index.array));o.bones=A.c.H.bones}out.ch[k]=o};
 chr(V.a,'他');chr(V.m,'我');if(V.k&&V.k.g.visible)chr(V.k,'工');(V.pals||[]).forEach((p,i)=>{if(p.g.visible)chr(p,'甲乙'[i])});
 const prop=(q,nm)=>{let vis=1;for(let o=q;o;o=o.parent)if(!o.visible)vis=0;if(!vis)return;q.updateMatrixWorld(true);q.traverse(o=>{if(!o.isMesh||!o.visible||!o.geometry.index||o.material!==T_.St.PR.mat)return;const g=o.geometry,I=g.index.array,mp=new Map(),P=[],J=[];const st=g.drawRange.start||0,c=Math.min(I.length,st+(g.drawRange.count===Infinity?I.length:g.drawRange.count));for(let i=st;i<c;i++){let j=mp.get(I[i]);if(j===undefined){j=P.length/3;mp.set(I[i],j);v.fromBufferAttribute(g.attributes.position,I[i]).applyMatrix4(o.matrixWorld);P.push(v.x,v.y,v.z)}J.push(j)}out.pr.push({n:nm,P:b64(new Float32Array(P)),I:b64(new Uint32Array(J))})})};
 for(const [A,k] of[[V.a,'他'],[V.m,'我'],[V.k,'工'],...(V.pals||[]).filter(p=>p.g.visible).map((p,i)=>[p,'甲乙'[i]])])if(A)for(const s of'LR')if(A.h[s].prop)prop(A.h[s].prop,k+'手上'+s+':'+A.h[s].pn);
 const own=(T_.G.f&&T_.G.f.own)||[];let en=0;for(const q of [...own,...(V.fly||[]),...(V.dd||[])])if(q.name==='env'&&!q.ghost)prop(q,'飛:env'+(en++));for(const q of own)if(q.name&&!['ribbon','env'].includes(q.name))prop(q,'道具:'+q.name);else if(q.isGroup&&!q.name)for(const c of q.children)if(c.name)prop(c,'道具:'+c.name);
 return out}'''
SC="p=>{const v=T_.G.V.m.h.L.P.clone().set(...p),q=T_.St.proj(v);return [Math.round(q.x),Math.round(q.y)]}"
CH={}
def f32(s): return np.frombuffer(base64.b64decode(s),'<f4').reshape(-1,3).astype('f8')
def u32(s): return np.frombuffer(base64.b64decode(s),'<u4').reshape(-1,3).astype('i8')
def part(b):
    m=re.search(r'\.(L|R)$',b); s=m.group(1) if m else ''
    if re.match(r'finger|metacarpal|wrist',b): return '手'+s
    if re.match(r'lowerarm',b): return '前臂'+s
    if re.match(r'upperarm',b): return '上臂'+s
    if re.match(r'upperleg|lowerleg|foot|toe',b): return '腿'
    if re.match(r'head|neck|jaw|eye|special|oculi|orbi|oris|temp|levator|risorius|tongue',b): return '頭'
    return '身'
def sub(P,I,mask):
    F=I[mask[I].all(1)]
    if not len(F): return None
    u,inv=np.unique(F,return_inverse=True); return P[u],inv.reshape(-1,3).astype('i8')
def comp(P,I,n):
    # 合併重複點後的連通塊
    k=np.round(P*1e5).astype('i8'); _,w=np.unique(k,axis=0,return_inverse=True); w=w.ravel(); par=np.arange(w.max()+1)
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components
    J=w[I]; m=len(par); A=sp.coo_matrix((np.ones(len(J)*2),(np.r_[J[:,0],J[:,1]],np.r_[J[:,1],J[:,2]])),shape=(m,m)); return connected_components(A,False)[1][w]
def inside(Q,P,F):
    """Q 在 (P,F) 裡面多深（公尺），不在裡面＝0"""
    lo,hi=P.min(0),P.max(0); m=((Q>lo)&(Q<hi)).all(1); d=np.zeros(len(Q))
    if not m.any(): return d
    q=Q[m]; w=np.asarray(igl.fast_winding_number(P,F,q)).ravel(); i=np.abs(w)>.55
    if i.any():
        r=igl.point_mesh_squared_distance(q[i],P,F)[0]; t=np.zeros(len(q)); t[i]=np.sqrt(np.maximum(r,0)); d[m]=t
    return d
def parts(D):
    S={}
    for k,o in D['ch'].items():
        if 'D' in o:
            I=u32(o['I']); dom=np.frombuffer(base64.b64decode(o['D']),'u1'); CH[o['id']]=dict(I=I,lab=np.array([part(b) for b in o['bones']])[dom])
        c=CH[o['id']]; P=f32(o['P'])
        for n in np.unique(c['lab']):
            r=sub(P,c['I'],c['lab']==n)
            if r: S[k+n]=r
    for p in D['pr']: S[p['n']]=(f32(p['P']),u32(p['I']))
    return S
def pairs(S):
    K=list(S); H=lambda k:'手' in k; out=[]
    for i,a in enumerate(K):
        for b in K[i+1:]:
            if a[0]==b[0] and a[0] in '他我工甲乙' and '手上' not in a and '手上' not in b:
                # 同一個人：手／前臂 對 頭、身、另一邊
                sa,sb=a[-1],b[-1]; ha=a[1:3] in('手L','手R') or a[1:3]=='前臂'; hb=b[1:3] in('手L','手R') or b[1:3]=='前臂'
                if ha and hb and sa!=sb: out.append((a,b))
                elif (ha and b[1:] in('頭','身','腿')) or (hb and a[1:] in('頭','身','腿')): out.append((a,b))
            elif '手上' in a or '手上' in b:
                p,q=(a,b) if '手上' in a else (b,a)
                pass  # 自己拿著的也要查
                if '上臂' in q: continue
                out.append((p,q))
            elif a.startswith('飛') or b.startswith('飛'):
                if '腿' in a or '腿' in b: continue
                out.append((a,b))
            elif a.startswith('道具') and b.startswith('道具'): continue
            elif a.startswith('道具') or b.startswith('道具'):
                q=b if a.startswith('道具') else a
                if '手' in q or '前臂' in q: out.append((a,b))
            elif not('腿' in a or '腿' in b): out.append((a,b))
    return out
LIM={'身':.012,'腿':.02}
def check(f,lim=.006):
    D=f.ev(DUMP)
    if not D: return []
    S=parts(D); R=[]
    for a,b in pairs(S):
        A,B=S[a],S[b]
        if (A[0].min(0)>B[0].max(0)).any() or (B[0].min(0)>A[0].max(0)).any(): continue
        d1=inside(A[0],*B); d2=inside(B[0],*A); m=max(d1.max(),d2.max()); p=A[0][d1.argmax()] if d1.max()>=d2.max() else B[0][d2.argmax()]
        L=max(lim,*[LIM.get(x[1:],0) if x[0]==y[0] else 0 for x,y in((a,b),(b,a))])
        if m>L and p[1]>-.004: R.append((round(m*1000,1),a,b,p))
    for k,(P,F) in S.items():
        if '手' in k or '前臂' in k or 'env' in k:
            z=P[(P[:,1]<-.006)&(P[:,1]>-.10)]
            if len(z) and f.ev("q=>q.some(p=>T_.St.inTb(p[0],p[2],-.015))",z[::max(1,len(z)//12)].tolist()): R.append((round(-z[:,1].min()*1000,1),k,'桌面',z[z[:,1].argmin()]))
    if R:
        q=f.ev('L=>L.map(p=>{const v=T_.G.V.m.h.L.P.clone().set(...p),q=T_.St.proj(v);return q.x>-4&&q.x<innerWidth+4&&q.y>-4&&q.y<innerHeight+4&&q.z<1})',[[float(v) for v in r[3]] for r in R]); R=[r for r,k in zip(R,q) if k]
    return sorted(R,key=lambda r:-r[0])

from clip import *
A={0:'pocket,laugh,drink,point,phone,talk',1:'phone,sip,pose,type',2:'hair,tea,gossip,fan,laugh',3:'drink,laugh,eat,sway',4:'napkin,wine,watch,cold',5:'flex,cheers,shades,laugh,crack',6:'tea,close,tie',7:'knit,soup,look,smile',8:'wipe,ladle,scold,hands'}
AUD='''()=>{
 const T=St.T;window.hmap=()=>{const s=V.set,g=s.root.geo,p=g.attributes.position,ix=g.index.array,N=300,cell=1.5/N,H=new Float32Array(N*N);for(let i=0;i<ix.length;i+=3){const a=ix[i],b=ix[i+1],c=ix[i+2];const Y=Math.max(p.getY(a),p.getY(b),p.getY(c));if(Y<.004||Y>.45)continue;const X=[p.getX(a),p.getX(b),p.getX(c)],Z=[p.getZ(a),p.getZ(b),p.getZ(c)];if(!St.inTb(X[0],Z[0],.05))continue;for(let u=0;u<=6;u++)for(let v=0;v<=6-u;v++){const w=6-u-v,x=(X[0]*u+X[1]*v+X[2]*w)/6,z=(Z[0]*u+Z[1]*v+Z[2]*w)/6,y=(p.getY(a)*u+p.getY(b)*v+p.getY(c)*w)/6,i=Math.floor((x+.75)/cell),j=Math.floor((z+.4)/cell);if(i>=0&&j>=0&&i<N&&j<N&&y>H[j*N+i])H[j*N+i]=y}}window.HM={N,cell,H}};
 window.vertsOf=(c,root)=>{const m=c.mesh,g=m.geometry,n=g.attributes.position.count,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,v=new St.T.Vector3();root.updateMatrixWorld(true);const out=[];for(let i=0;i<n;i++){let b=0,w=0;for(let k=0;k<4;k++)if(sw.getComponent(i,k)>w){w=sw.getComponent(i,k);b=si.getComponent(i,k)}m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);out.push([v.x,v.y,v.z,b])}return out};
 window.aud=(me)=>{const A0=me?V.m:V.a,bn=A0.c.H.bones,o={body:0,bn:0,arm:0,an:0,prop:0,pn:0,at:null};const {N,cell,H}=HM;for(const q of vertsOf(A0.c,A0.root)){const [x,y,z,b]=q,n=bn[b],arm=/arm|wrist|finger|clav|metac/.test(n);if(y<0&&y>-.40&&St.inTb(x,z)){const zf=St.TB.cz-St.TB.b*Math.pow(Math.max(0,1-Math.pow(Math.abs(x)/St.TB.a,St.TB.n)),1/St.TB.n),d=z-zf;if(arm){if(y>-.05){const e=Math.min(d,-y);if(e>.002&&(!me||z<.66)){o.an++;if(e>o.arm){o.arm=e;o.aa=[+x.toFixed(2),+z.toFixed(2),+y.toFixed(3),n]}}}else if(d>.005&&!me){o.an++;const e=Math.min(d,.05);if(e>o.arm){o.arm=e;o.aa=[+x.toFixed(2),+z.toFixed(2),+y.toFixed(3),n]}}}else if(d>.002){o.bn++;o.body=Math.max(o.body,d)}}else if(y>0){const i=Math.floor((x+.75)/cell),j=Math.floor((z+.4)/cell);if(i>=0&&j>=0&&i<N&&j<N){const e=H[j*N+i]-y;if(e>.006){o.pn++;if(e>o.prop){o.prop=e;o.at=[+x.toFixed(2),+z.toFixed(2),+y.toFixed(2),n]}}}}}for(const k of['body','arm','prop'])o[k]=+(o[k]*1000).toFixed(0);return o};
 // 手指對手指、手指對臉和身體
 window.hh=(me)=>{const A0=me?V.m:V.a,B=A0.c.B,T=St.T,seg={L:[],R:[]},w=n=>B[n].getWorldPosition(new T.Vector3());A0.root.updateMatrixWorld(true);const o={hh:0,hb:0,a:'',b:''};for(const s of['L','R'])for(let f=1;f<=5;f++){const p=[w('wrist.'+s),w(`finger${f}-1.${s}`),w(`finger${f}-2.${s}`),w(`finger${f}-3.${s}`)],t=new T.Vector3().copy(A0.r.arm[s].tip[f-1]).applyMatrix4(B[`finger${f}-3.${s}`].matrixWorld);p.push(t);for(let k=0;k<4;k++)seg[s].push([p[k],p[k+1],k?.0075:.011,f+'-'+k])}
  const D=(a,b,c,d)=>{const u=b.clone().sub(a),v=d.clone().sub(c),q=a.clone().sub(c),A=u.dot(u),B_=u.dot(v),C=v.dot(v),D_=u.dot(q),E=v.dot(q),den=A*C-B_*B_;let s=den>1e-9?(B_*E-C*D_)/den:0;s=Math.max(0,Math.min(1,s));let t=(B_*s+E)/C;t=Math.max(0,Math.min(1,t));s=Math.max(0,Math.min(1,(B_*t-D_)/A));return a.clone().addScaledVector(u,s).distanceTo(c.clone().addScaledVector(v,t))};
  for(const p of seg.L)for(const q of seg.R){const e=p[2]+q[2]-D(p[0],p[1],q[0],q[1]);if(e>o.hh){o.hh=e;o.a=p[3]+'/'+q[3]}}
  if(!me){const g=A0.c.mesh.geometry,m=A0.c.mesh,bn=A0.c.H.bones,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,ix=g.index.array,n=g.attributes.position.count,P=new Float32Array(n*3),K=new Uint8Array(n),v=new T.Vector3();for(let i=0;i<n;i++){let b=0,w_=0;for(let k=0;k<4;k++)if(sw.getComponent(i,k)>w_){w_=sw.getComponent(i,k);b=si.getComponent(i,k)}if(/arm|wrist|finger|clav|metac/.test(bn[b]))continue;K[i]=1;m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);P[i*3]=v.x;P[i*3+1]=v.y;P[i*3+2]=v.z}
   // 往 +z 射線：點的前面有幾層皮（奇數＝在裡面）；取最近的前表面距離當深度
   for(const s of['L','R'])for(const q of seg[s]){for(const r of[.5,1]){const p=q[0].clone().lerp(q[1],r);let c=0,dz=9;for(let i=0;i<ix.length;i+=3){const a=ix[i],b=ix[i+1],d=ix[i+2];if(!K[a]||!K[b]||!K[d])continue;const x1=P[a*3]-p.x,y1=P[a*3+1]-p.y,x2=P[b*3]-p.x,y2=P[b*3+1]-p.y,x3=P[d*3]-p.x,y3=P[d*3+1]-p.y;const A=x2*y3-x3*y2,B2=x3*y1-x1*y3,C=x1*y2-x2*y1;if(!((A>=0&&B2>=0&&C>=0)||(A<=0&&B2<=0&&C<=0)))continue;const S=A+B2+C;if(!S)continue;const z=(A*P[a*3+2]+B2*P[b*3+2]+C*P[d*3+2])/S-p.z;if(z>0){c++;dz=Math.min(dz,z)}else dz=Math.min(dz,1e9)}if(c%2&&dz<8&&dz>o.hb){o.hb=dz;o.b=s+q[3]}}}}
  o.hh=+(o.hh*1000).toFixed(0);o.hb=+(o.hb*1000).toFixed(0);return o}}'''
def run(L,ids,ts=(.5,1.1,1.9)):
    bad=[]
    for i in ids:
        L.open(i); L.ev("hmap()"); id=L.ev("V.d.id")
        for a in ['ready']+A[i].split(',')+['guard','!hurtL','!hurtR','win']:
            if a[0]=='!': L.ev("s=>{state('stun',{left:3});V.a.hs=s;V.a.fling(s,1)}",a[-1])
            elif a in('guard','win','ready'): L.ev("a=>state(a)",a)
            else: L.ev("a=>state('act',{act:a})",a)
            w=dict(body=0,arm=0,prop=0,at=None,aa=None); t0=0
            for t in ts:
                L.ev("t=>step(t,1/30)",t-t0); t0=t; r=L.ev("aud()")
                for k in('body','arm','prop'):
                    if r[k]>w[k]: w[k]=r[k]; 
                    if k=='arm' and r[k]==w[k]: w['aa']=r.get('aa')
                    if k=='prop' and r[k]==w[k] and r['at']: w['at']=r['at']
            h=L.ev('hh(0)'); w['hh']=h['hh'];w['hb']=h['hb']; w['x']=h['a']+' '+h['b']
            if h['hh']>4 or h['hb']>6: print(id,a,'手碰手',h['hh'],h['a'],'手進身體',h['hb'],h['b'],flush=True)
            if w['body'] or w['arm']>3 or w['prop']: bad.append((id,a,w)); print(id,a,w,flush=True)
    return bad
if __name__=='__main__':
    L=Lab(quiet=True); L.ev(JS); L.ev(AUD); run(L,[int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '0,1,2,3,4,5,6,7,8').split(',')]); print('err',L.g.errs[:3]); L.close()

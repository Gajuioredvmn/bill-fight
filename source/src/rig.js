// 骨架動作：身體傾轉、兩節手臂解算（手腕最多彎 42 度，其餘分攤到前臂）、手指姿勢
import * as T from 'three';
export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const _m=new T.Matrix4(),X=v3(),Y=v3(),Z=v3(),_q=new T.Quaternion(),ID=new T.Quaternion();
function basis(x,y,o){X.copy(x).normalize();Z.copy(X).cross(y);if(Z.lengthSq()<1e-10)Z.set(0,0,1).cross(X);Z.normalize();Y.copy(Z).cross(X);_m.makeBasis(X,Y,Z);return o.setFromRotationMatrix(_m)}
const rad=Math.PI/180,clamp=(v,a,b)=>v<a?a:v>b?b:v;
// 手指姿勢：[拇指,食指,中指,無名指,小指] 各三節角度；sp 張開
export const POSE={
 relax:{f:[[8,10,12],[18,24,14],[22,28,16],[26,32,18],[30,34,20]],sp:2},
 open:{f:[[-14,-6,-4],[-6,2,2],[-8,2,2],[-6,3,2],[-4,4,3]],sp:11},
 flat:{f:[[6,4,4],[4,4,3],[4,4,3],[4,5,3],[5,6,4]],sp:1},
 fist:{f:[[30,34,40],[78,92,58],[82,94,58],[84,92,58],[84,88,56]],sp:-1},
 grip:{f:[[24,18,20],[46,46,24],[50,48,26],[56,54,30],[62,58,34]],sp:0},
 pinch:{f:[[26,20,18],[44,42,20],[46,44,22],[66,66,40],[72,70,44]],sp:0},
 point:{f:[[30,34,36],[2,4,3],[80,90,56],[84,92,58],[84,88,56]],sp:0},
 claw:{f:[[4,18,24],[14,44,34],[14,46,36],[16,46,36],[18,46,36]],sp:9},
 cup:{f:[[16,16,16],[34,40,24],[38,42,26],[42,44,28],[46,46,30]],sp:1}};
export class Rig{
 constructor(c){this.c=c;const H=c.H,J=this.J={};H.bones.forEach((b,i)=>J[b]=v3(...H.jp[i]));this.B=c.B;this.par={};H.bones.forEach((b,i)=>this.par[b]=H.par[i]>=0?H.bones[H.par[i]]:null);
  this.arm={};for(const s of['L','R']){const j=n=>J[n+'.'+s],a={s,sg:s==='L'?1:-1};a.u=j('lowerarm01').clone().sub(j('upperarm01'));a.f=j('wrist').clone().sub(j('lowerarm01'));a.a=a.u.length();a.b=a.f.length();a.h=a.u.clone().cross(a.f).normalize();a.qU=basis(a.u,a.h,new T.Quaternion()).invert();a.qF=basis(a.f,a.h,new T.Quaternion()).invert();a.fd=a.f.clone().normalize();
   a.F=j('finger3-1').clone().sub(j('wrist')).normalize();a.S=j('finger2-1').clone().sub(j('finger5-1')).normalize();a.N=a.F.clone().cross(a.S).normalize();if(a.N.y>0)a.N.negate();a.qH=basis(a.F,a.N,new T.Quaternion()).invert();a.len=j('finger3-1').distanceTo(j('wrist'));
   a.fing=[1,2,3,4,5].map(f=>[1,2,3].map(k=>{const p=j(`finger${f}-${k}`),n=k<3?j(`finger${f}-${k+1}`):v3(...H.tips[`finger${f}-3.${s}`]),d=n.clone().sub(p).normalize();let ax=d.clone().cross(a.N).normalize();if(f===1){const to=j('finger2-1').clone().add(j('finger3-1')).multiplyScalar(.5).addScaledVector(a.N,.03).sub(p).normalize();ax=d.clone().cross(to).normalize()}return{b:this.B[`finger${f}-${k}.${s}`],ax}}));
   a.ch=[1,2,3,4,5].map(f=>{const c=[];for(let k=`finger${f}-3.${s}`;k&&k!=='wrist.'+s;k=this.par[k])c.unshift(this.B[k]);return c});a.tip=[1,2,3,4,5].map(f=>v3(...H.tips[`finger${f}-3.${s}`]).sub(j(`finger${f}-3`)));
   a.base={};for(const n of['upperarm02','lowerarm01','lowerarm02','wrist'])a.base[n]=this.B[n+'.'+s].position.clone();a.cur=POSE.relax.f.map(q=>q.slice());a.sp=2;
   a.grip=j('finger2-3').clone().add(j('finger1-3')).multiplyScalar(.5).sub(j('wrist'));a.palm=j('finger3-1').clone().sub(j('wrist')).multiplyScalar(.75).addScaledVector(a.N,.02);this.arm[s]=a}
  this.lean=v3();this.head=v3();this.eye={x:0,y:0};this.sh={L:v3(),R:v3()};this.breath=0;this._S=v3();this._W=v3();this._E=v3();this.maxBend=42;this.fr={L:null,R:null}}
 // 身體：lean x 前傾 y 轉身 z 側傾（弧度）；head 同
 body(){const B=this.B,l=this.lean,h=this.head;B.root.quaternion.identity();B.spine05.rotation.set(l.x*.30,l.y*.25,l.z*.30);B.spine03.rotation.set(l.x*.40,l.y*.35,l.z*.40);B.spine01.rotation.set(l.x*.30-this.breath*.03,l.y*.40,l.z*.30);
  B.neck01.rotation.set(h.x*.4-l.x*.35,h.y*.35-l.y*.3,h.z*.4-l.z*.3);B.head.rotation.set(h.x*.6-l.x*.25,h.y*.65-l.y*.3,h.z*.6-l.z*.3);for(const s of['L','R']){const c=this.sh[s];B['clavicle.'+s].rotation.set(c.x,c.y,c.z+(s==='L'?1:-1)*this.breath*.02);if(B['eye.'+s])B['eye.'+s].rotation.set(this.eye.y,this.eye.x,0)}}
 fk(b,o={p:v3(),q:new T.Quaternion()}){const ch=[];for(let k=b;k;k=this.par[k])ch.push(k);o.p.set(0,0,0);o.q.identity();for(let i=ch.length-1;i>=0;i--){const x=this.B[ch[i]];o.p.add(_v.copy(x.position).applyQuaternion(o.q));o.q.multiply(x.quaternion)}return o}
 // 手：腕位置 P、手指方向 F、掌心方向 N（都在人物自己的座標）；pole 手肘方向
 reach(s,P,F,N,pole){const a=this.arm[s];(a.lW||=v3()).copy(P);(a.lp||=v3()).copy(pole||_dp.set(a.sg*.55,-1,-.15));const B=this.B,cl=this.fk('clavicle.'+s,_f1),S=this._S.copy(B['upperarm01.'+s].position).applyQuaternion(cl.q).add(cl.p),W=this._W.copy(P),d=W.clone().sub(S);let L=d.length(),mx=(a.a+a.b)*.997,k=1;if(L>mx){k=Math.min(1.22,L/mx);if(L>mx*k)W.copy(S).addScaledVector(d,mx*k/L),L=mx*k}
  const A=a.a*k,C=a.b*k;L=Math.max(L,Math.abs(A-C)+.01);d.copy(W).sub(S).normalize();const x=(A*A-C*C+L*L)/(2*L),r=Math.sqrt(Math.max(0,A*A-x*x)),p=_v2.copy(pole||_dp.set(a.sg*.55,-1,-.15));p.addScaledVector(d,-p.dot(d)).normalize();const E=this._E.copy(S).addScaledVector(d,x).addScaledVector(p,r);a.elbow=E.clone();
  const u=E.clone().sub(S),f=W.clone().sub(E),h=u.clone().cross(f).normalize();
  // 肘關節軸和原本同向
  const qU=basis(u,h,new T.Quaternion()).multiply(a.qU),qF=basis(f,h,new T.Quaternion()).multiply(a.qF);
  const fd=f.normalize(),F2=_v3.copy(F).normalize(),ang=Math.acos(clamp(F2.dot(fd),-1,1)),mb=this.maxBend*rad;if(ang>mb){const ax=fd.clone().cross(F2);if(ax.lengthSq()<1e-8)ax.set(1,0,0);ax.normalize();F2.copy(fd).applyAxisAngle(ax,mb)}a.bend=Math.min(ang,mb)/rad;
  const qH=basis(F2,N,new T.Quaternion()).multiply(a.qH),rel=qF.clone().invert().multiply(qH);
  // 扭轉平均分給手肘下、前臂、手腕三段，袖子才不會擰成一條
  const pr=rel.x*a.fd.x+rel.y*a.fd.y+rel.z*a.fd.z,tw=new T.Quaternion(a.fd.x*pr,a.fd.y*pr,a.fd.z*pr,rel.w).normalize();if(tw.w<0)tw.set(-tw.x,-tw.y,-tw.z,-tw.w);const t1=ID.clone().slerp(tw,.26),half=ID.clone().slerp(tw,.62);
  B['upperarm01.'+s].quaternion.copy(cl.q).invert().multiply(qU);B['upperarm02.'+s].quaternion.identity();B['lowerarm01.'+s].quaternion.copy(qU).invert().multiply(qF).multiply(t1);B['lowerarm02.'+s].quaternion.copy(t1).invert().multiply(half);B['wrist.'+s].quaternion.copy(half).invert().multiply(rel);
  for(const n in a.base)B[n+'.'+s].position.copy(a.base[n]).multiplyScalar(k)}
 // 指尖離下面的東西多高（負的就是插進去了）。top(p) 給那個位置桌面、托盤的高度
 pts(s){const a=this.arm[s],w=this.fk('wrist.'+s,_f2),o=[];this.wr=w;for(let i=0;i<5;i++){_a.copy(w.p);_q2.copy(w.q);const c=a.ch[i],n=c.length;for(let k=0;k<n;k++){_a.add(_c.copy(c[k].position).applyQuaternion(_q2));_q2.multiply(c[k].quaternion);if(k===n-3){o.push(w.p.clone().lerp(_a,.4),w.p.clone().lerp(_a,.7))}if(k>=n-3)o.push(_a.clone())}o.push(_a.add(_c.copy(a.tip[i]).applyQuaternion(_q2)).clone())}return o}
 low(s,top,all){const R=this.fr[s]?.f;if(all){let m=9;for(const p of this.pts(s))m=Math.min(m,p.y-top(p)-.010);return m}const a=this.arm[s],w=this.fk('wrist.'+s,_f2);let m=9;for(let i=0;i<5;i++){_a.copy(w.p);_q2.copy(w.q);const c=a.ch[i],n=c.length;for(let k=0;k<n;k++){_a.add(_c.copy(c[k].position).applyQuaternion(_q2));_q2.multiply(c[k].quaternion);if(k>=n-2)m=Math.min(m,_a.y-top(_a)-(R?Math.max(R[i][Math.max(0,k-n+2)],i?.0125:.016)+.0015:i?.0125:.016))}_a.add(_c.copy(a.tip[i]).applyQuaternion(_q2));m=Math.min(m,_a.y-top(_a)-(R?Math.max(.012,R[i][2]*.92):.012))}return m}
 // 大拇指往掌心前面轉（拿東西時夾在前面）
 opp(a,b){if(a.ts)b.quaternion.premultiply(_q.setFromAxisAngle(a.N,a.ts*rad*a.sg));b.quaternion.premultiply(_q.setFromAxisAngle(a.F,-a.to*rad*a.sg))}
 bendK(s,q){const a=this.arm[s];for(let i=0;i<5;i++)for(let k=0;k<3;k++){const g=a.fing[i][k],c=a.cur[i][k];g.b.quaternion.setFromAxisAngle(g.ax,(c>0?c*q:c)*rad);if(k===0&&i===0&&(a.to||a.ts))this.opp(a,g.b);if(k===0&&i>0){_q.setFromAxisAngle(a.N,(i-2.5)*a.sp*.5*rad*a.sg);g.b.quaternion.premultiply(_q)}}}
 // 手指貼著桌面，不插進去：先把手指攤平，還不夠就回傳手腕要抬多少
 settle(s,top,all){const l1=this.low(s,top,all);if(l1>=-.0004)return 0;this.bendK(s,.12);const l0=this.low(s,top,all);if(l0>=0){let lo=.12,hi=1;for(let i=0;i<6;i++){const m=(lo+hi)/2;this.bendK(s,m);if(this.low(s,top,all)>=0)lo=m;else hi=m}this.bendK(s,lo);return 0}if(l0>=l1-.0003)return -l0;this.bendK(s,1);return -l1}
 fingers(s,pose,sm=1){const a=this.arm[s],p=typeof pose==='string'?POSE[pose]:pose;a.sp+=(p.sp-a.sp)*sm;a.to=(a.to||0)+((p.to||0)-(a.to||0))*sm;a.ts=(a.ts||0)+((p.ts||0)-(a.ts||0))*sm;for(let i=0;i<5;i++)for(let k=0;k<3;k++){a.cur[i][k]+=(p.f[i][k]-a.cur[i][k])*sm;const g=a.fing[i][k];g.b.quaternion.setFromAxisAngle(g.ax,a.cur[i][k]*rad);if(k===0&&i===0&&(a.to||a.ts))this.opp(a,g.b);if(k===0&&i>0){_q.setFromAxisAngle(a.N,(i-2.5)*a.sp*.5*rad*a.sg);g.b.quaternion.premultiply(_q)}}}
}
const _a=v3(),_c=v3(),_q2=new T.Quaternion(),_f2={p:v3(),q:new T.Quaternion()};const _v=v3(),_v2=v3(),_v3=v3(),_dp=v3(),_f1={p:v3(),q:new T.Quaternion()};

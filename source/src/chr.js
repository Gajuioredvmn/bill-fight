// 角色：讀二進位、厚塗材質、骨架、表情
import * as T from 'three'; import {unzlibSync} from 'fflate';
export async function bin(u){const s=atob((await(await fetch(u)).json()).z),n=s.length,b=new Uint8Array(n);for(let i=0;i<n;i++)b[i]=s.charCodeAt(i);const o=unzlibSync(b);return o.byteOffset===0&&o.byteLength===o.buffer.byteLength?o.buffer:o.buffer.slice(o.byteOffset,o.byteOffset+o.byteLength)}
export const brush={value:null},time={value:0};
export const LIT={key:{value:new T.Vector3(-.45,.75,.62).normalize()},keyC:{value:new T.Color(1.16,1.05,.90)},mid:{value:new T.Color(.86,.72,.70)},shade:{value:new T.Color(.44,.33,.50)},rim:{value:new T.Vector3(.85,.35,-.55).normalize()},rimC:{value:new T.Color(.35,.95,1.05)},hi:{value:.30},ink:{value:new T.Color(.13,.045,.06)},flash:{value:0},flashC:{value:new T.Color(1,1,1)}};
const V=`
#include <common>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
attribute vec4 aC; varying vec2 vU; varying vec4 vC; varying vec3 vN,vP,vR; uniform float uInk;
void main(){
 vU=uv; vC=aC; vR=position;
 #include <beginnormal_vertex>
 #include <morphnormal_vertex>
 #include <skinbase_vertex>
 #include <skinnormal_vertex>
 #include <defaultnormal_vertex>
 #include <begin_vertex>
 #include <morphtarget_vertex>
 #include <skinning_vertex>
 #include <project_vertex>
 vN=normalize(transformedNormal); vP=mvPosition.xyz;
 #ifdef OUTLINE
  float d=-mvPosition.z; vec3 n=-normalize(transformedNormal); mvPosition.xyz+=n*uInk*aC.y*(.35+.75*d); mvPosition.xyz+=normalize(mvPosition.xyz)*.010*(1.-min(1.,aC.y*1.4)); gl_Position=projectionMatrix*mvPosition;
 #endif
}`;
const F=`
uniform sampler2D map,uBrush; uniform vec3 uKey,uKeyC,uMid,uShade,uRim,uRimC,uInkC,uFlashC,uTint; uniform float uHi,uFlash,uCut,uAlpha; varying vec2 vU; varying vec4 vC; varying vec3 vN,vP,vR;
float br(vec3 p,vec3 n){vec3 a=abs(n);vec2 q=a.z>a.x&&a.z>a.y?p.xy:a.x>a.y?p.zy:p.xz;return texture2D(uBrush,q*2.1).r;}
void main(){
 vec4 t=texture2D(map,vU); if(t.a<uCut) discard;
 #ifdef OUTLINE
  gl_FragColor=vec4(mix(uInkC,t.rgb*uInkC*2.2,.55),1.); gl_FragColor.rgb=mix(gl_FragColor.rgb,uFlashC*.9,uFlash);
 #else
  vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; vec3 v=normalize(-vP); float b=br(vR,n)-.5,ao=vC.r; vec3 c=t.rgb*uTint;
  if(vC.a>.2&&vC.a<.3){gl_FragColor=vec4(mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(.41666))-.055,step(vec3(.0031308),c)),1.);return;}
  float l=dot(n,uKey)*.5+.5; l=l*mix(.52,1.,smoothstep(.15,.85,ao))+b*.13;
  float s1=smoothstep(.40,.47,l),s2=smoothstep(.66,.74,l),s3=smoothstep(.93,.97,l+b*.06);
  vec3 o=c*uShade; o=mix(o,c*uMid,s1); o=mix(o,c*uKeyC,s2); o+=s3*uHi*(c*.5+.35)*vC.a*0.+s3*uHi*c;
  o=mix(o,o*vec3(.80,.66,.72),(1.-smoothstep(.12,.62,ao+b*.18))*.75);
  float f=1.-max(dot(n,v),0.),r=f*f*smoothstep(-.15,.55,dot(n,uRim))+b*.10; o+=smoothstep(.30,.42,r)*uRimC*(c*.7+.22)*mix(.12,1.,smoothstep(.10,.34,ao));
  if(vC.b>.05){vec3 h=normalize(uKey+v);float s=pow(max(dot(n,h),0.),mix(24.,90.,vC.b));o+=smoothstep(.45,.6,s+b*.1)*vC.b*vec3(1.,.97,.9)*.75;}
  if(vC.a>.45&&vC.a<.55){float e=dot(n,v);vec3 h=normalize(vec3(-.36,.40,1.));o=c*mix(uMid,uKeyC,smoothstep(.30,.62,l));o*=mix(.80,1.,smoothstep(.05,.45,ao));o=mix(o,vec3(1.),smoothstep(.955,.966,dot(n,h)));vec3 h2=normalize(vec3(.34,-.36,1.));o=mix(o,vec3(.9,.95,1.),.55*smoothstep(.985,.992,dot(n,h2)));}
  if(vC.a>.7&&vC.a<.8)o=c*uMid*mix(.62,1.18,smoothstep(.05,.75,ao+b*.12));
  gl_FragColor=vec4(mix(o,uFlashC,uFlash),uAlpha);
 #endif
 gl_FragColor.rgb=mix(gl_FragColor.rgb*12.92,1.055*pow(max(gl_FragColor.rgb,vec3(0.)),vec3(.41666))-.055,step(vec3(.0031308),gl_FragColor.rgb));
}`;
export function paint(map,o={}){
 const u={map:{value:map},uBrush:brush,uKey:LIT.key,uKeyC:LIT.keyC,uMid:LIT.mid,uShade:LIT.shade,uRim:LIT.rim,uRimC:LIT.rimC,uInkC:LIT.ink,uHi:LIT.hi,uFlash:o.flash||LIT.flash,uFlashC:LIT.flashC,uTint:{value:new T.Color(1,1,1)},uCut:{value:o.cut??.5},uInk:{value:o.ink??.0042},uAlpha:{value:1}};
 const m=new T.ShaderMaterial({vertexShader:V,fragmentShader:F,uniforms:u,side:o.side??T.DoubleSide});
 const k=new T.ShaderMaterial({vertexShader:V,fragmentShader:F,uniforms:u,side:T.BackSide,defines:{OUTLINE:1}}); m.ink=k; return m}
export async function load(name,base='a/'){
 const [b,tx]=await Promise.all([bin(base+name+'.json'),new T.TextureLoader().loadAsync(base+name+'.webp')]);
 tx.flipY=false; tx.colorSpace=T.SRGBColorSpace; tx.anisotropy=4; tx.generateMipmaps=true; return new Chr(b,tx,name)}
export class Chr{
 constructor(b,tx,name){
  const dv=new DataView(b),hl=dv.getUint32(4,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,8,hl))),o=8+hl,at=(k,C)=>new C(b,o+H.at[k][0],H.at[k][1]);
  this.H=H;this.name=name;const n=H.n,g=new T.BufferGeometry(),q=at('p',Uint16Array),p=new Float32Array(n*3); for(let i=0;i<n;i++)for(let k=0;k<3;k++)p[i*3+k]=H.lo[k]+q[i*3+k]/65535*(H.hi[k]-H.lo[k]);
  g.setAttribute('position',new T.BufferAttribute(p,3)); const nn=at('n',Int8Array),N=new Float32Array(n*3); for(let i=0;i<n;i++)for(let k=0;k<3;k++)N[i*3+k]=nn[i*4+k]/127; g.setAttribute('normal',new T.BufferAttribute(N,3));
  g.setAttribute('uv',new T.BufferAttribute(at('u',Uint16Array),2,true)); g.setAttribute('skinIndex',new T.BufferAttribute(at('b',Uint8Array),4)); g.setAttribute('skinWeight',new T.BufferAttribute(at('w',Uint8Array),4,true)); g.setAttribute('aC',new T.BufferAttribute(at('c',Uint8Array),4,true));
  g.setIndex(new T.BufferAttribute(at('i',n<65536?Uint16Array:Uint32Array),1)); this.mi={}; const ma=[];
  for(const k in H.morph){const [s,c]=H.morph[k],ix=at('mi_'+k,Uint16Array),d=at('md_'+k,Int16Array),a=new Float32Array(n*3); for(let i=0;i<c;i++){const j=ix[i]*3;a[j]=d[i*3]*s;a[j+1]=d[i*3+1]*s;a[j+2]=d[i*3+2]*s} this.mi[k]=ma.length; ma.push(new T.BufferAttribute(a,3))}
  if(ma.length){g.morphAttributes.position=ma; g.morphTargetsRelative=true}
  this.B={};const bs=H.bones.map((nm,i)=>{const x=new T.Bone();x.name=nm;const w=new T.Vector3(...H.jp[i]);x.userData.w=w;if(H.par[i]>=0)x.position.copy(w).sub(new T.Vector3(...H.jp[H.par[i]]));else x.position.copy(w);this.B[nm]=x;return x}); bs.forEach((x,i)=>H.par[i]>=0&&bs[H.par[i]].add(x));
  this.flash={value:0}; const mt=paint(tx,{flash:this.flash}); this.mat=mt; const me=new T.SkinnedMesh(g,mt),root=new T.Group(); root.add(bs[0]); const sk=new T.Skeleton(bs,bs.map(x=>new T.Matrix4().makeTranslation(-x.userData.w.x,-x.userData.w.y,-x.userData.w.z)));
  me.bind(sk,new T.Matrix4()); me.frustumCulled=false; const ou=new T.SkinnedMesh(g,mt.ink); ou.bind(sk,new T.Matrix4()); ou.frustumCulled=false; ou.morphTargetInfluences=me.morphTargetInfluences; ou.renderOrder=-1; root.add(me,ou); this.mesh=me; this.ou=ou; this.root=root; this.sk=sk; this.lm=H.lm; this.x=H.extra||{}}
 face(k,v){const i=this.mi[k]; if(i!==undefined&&this.mesh.morphTargetInfluences)this.mesh.morphTargetInfluences[i]=v}
}

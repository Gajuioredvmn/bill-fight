// 場景與道具：烘好的燈光＋厚塗
import * as T from 'three'; import {brush,LIT,bin} from './chr.js';
export const ENV={haze:{value:new T.Color('#3a1a22')},hz:{value:new T.Vector4(1.6,4.6,.42,.18)},dim:{value:1},sat:{value:1},time:{value:0},shadow:{value:null},shM:{value:new T.Matrix4()},shOn:{value:0},shC:{value:new T.Color(.42,.30,.42)}};
const V=`attribute vec4 aC;attribute vec4 aL;varying vec2 vU;varying vec4 vC,vS;varying vec3 vL,vN,vW,vP;uniform float uInk;uniform mat4 uShM;
#include <common>
void main(){vU=uv;vC=aC;vL=aL.rgb*2.4;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vN=normalize(mat3(modelMatrix)*normal);vec4 mv=viewMatrix*w;vP=mv.xyz;vS=uShM*w;
#ifdef OUTLINE
 float d=-mv.z;mv.xyz+=normalize(normalMatrix*normal)*uInk*aC.y*(.35+.75*min(d,2.4));if(aC.y<.02)mv.xyz+=normalize(mv.xyz)*.02;
#endif
gl_Position=projectionMatrix*mv;}`;
const F=`uniform sampler2D map,uBrush,uSh;uniform vec3 uHaze,uInkC,uTint,uShC,uKey,uKeyC,uMid,uShade;uniform vec4 uHz;uniform float uDim,uSat,uLive,uShOn,uAlpha,uGlowK;varying vec2 vU;varying vec4 vC,vS;varying vec3 vL,vN,vW,vP;
float br(vec3 p,vec3 n){vec3 a=abs(n);vec2 q=a.z>a.x&&a.z>a.y?p.xy:a.x>a.y?p.zy:p.xz;return texture2D(uBrush,q*1.15).r;}
float un(vec4 v){return dot(v,vec4(1./(256.*256.*256.),1./(256.*256.),1./256.,1.));}
void main(){vec3 t=texture2D(map,vU).rgb*uTint;float d=-vP.z,h=smoothstep(uHz.x,uHz.y,d);
#ifdef OUTLINE
 vec3 o=mix(uInkC,t*uInkC*2.2,.5);
#else
 vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;float b=br(vW,n)-.5;vec3 l=vL;
 if(uLive>.5){float k=dot(n,uKey)*.5+.5+b*.14;l=mix(uShade,uMid,smoothstep(.40,.47,k));l=mix(l,uKeyC,smoothstep(.66,.74,k));}
 else{float m=max(l.r,max(l.g,l.b))+1e-4;float q=m+b*.22;float s=.30*smoothstep(.16,.24,q)+.30*smoothstep(.42,.52,q)+.27*smoothstep(.78,.90,q)+.24*smoothstep(1.18,1.32,q)+.20;l=l/m*mix(m,s*1.12,.72);l=mix(l,l*vec3(.86,.78,1.04),1.-smoothstep(.2,.8,m));}
 vec3 o=t*l*uDim;float a=vC.r+b*.2;o*=mix(vec3(.46,.36,.44),vec3(1.),smoothstep(.10,.72,a));
 if(uShOn>.5){vec3 s=vS.xyz/vS.w;if(s.x>0.&&s.x<1.&&s.y>0.&&s.y<1.&&s.z<1.){float k=0.;vec2 e=vec2(1./1024.);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)k+=step(s.z-.0025,texture2D(uSh,s.xy+vec2(i,j)*e*1.5+b*e*3.).r);o*=mix(uShC,vec3(1.),smoothstep(.25,.7,k/9.));}}
 if(vC.b>.02){vec3 v=normalize(cameraPosition-vW),hh=normalize(v+normalize(vec3(-.4,1.,.45)));float s=pow(max(dot(n,hh),0.),42.);o+=smoothstep(.35,.55,s+b*.12)*vC.b*.55*uDim;}
 o=mix(o,t*uGlowK,vC.a);
#endif
 float g=dot(o,vec3(.3,.59,.11));o=mix(vec3(g),o,uSat*(1.-h*uHz.w));o=mix(o,uHaze,h*uHz.z*(1.-vC.a*.6));
 gl_FragColor=vec4(o,uAlpha);
 gl_FragColor.rgb=mix(gl_FragColor.rgb*12.92,1.055*pow(max(gl_FragColor.rgb,vec3(0.)),vec3(.41666))-.055,step(vec3(.0031308),gl_FragColor.rgb));
}`;
export function envMat(map,o={}){const u={map:{value:map},uBrush:brush,uSh:ENV.shadow,uShM:ENV.shM,uShOn:o.recv?ENV.shOn:{value:0},uShC:ENV.shC,uHaze:ENV.haze,uHz:o.live?{value:new T.Vector4(9,10,0,0)}:ENV.hz,uInkC:LIT.ink,uInk:{value:o.ink??.0040},uTint:{value:new T.Color(1,1,1)},uDim:o.live?{value:1}:ENV.dim,uSat:ENV.sat,uLive:{value:o.live?1:0},uKey:LIT.key,uKeyC:LIT.keyC,uMid:LIT.mid,uShade:LIT.shade,uAlpha:{value:1},uGlowK:{value:1.12}};
 const m=new T.ShaderMaterial({vertexShader:V,fragmentShader:F,uniforms:u,side:T.DoubleSide}),k=new T.ShaderMaterial({vertexShader:V,fragmentShader:F,uniforms:u,side:T.BackSide,defines:{OUTLINE:1}});m.ink=k;return m}
export async function loadSet(name,o={},base='a/'){
 const [b,tx]=await Promise.all([bin(base+name+'.json'),new T.TextureLoader().loadAsync(base+name+'.webp')]);tx.flipY=false;tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=4;
 const dv=new DataView(b),hl=dv.getUint32(4,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,8,hl))),of=8+hl,at=(k,C)=>new C(b,of+H.at[k][0],H.at[k][1]),n=H.n,q=at('p',Uint16Array),p=new Float32Array(n*3),nn=at('n',Int8Array),N=new Float32Array(n*3);
 for(let i=0;i<n;i++)for(let k=0;k<3;k++){p[i*3+k]=H.lo[k]+q[i*3+k]/65535*(H.hi[k]-H.lo[k]);N[i*3+k]=nn[i*4+k]/127}
 const A={position:new T.BufferAttribute(p,3),normal:new T.BufferAttribute(N,3),uv:new T.BufferAttribute(at('u',Uint16Array),2,true),aC:new T.BufferAttribute(at('c',Uint8Array),4,true),aL:new T.BufferAttribute(at('l',Uint8Array),4,true)},ix=at('i',n<65536?Uint16Array:Uint32Array),mat=envMat(tx,o);
 const mk=(s,c)=>{const g=new T.BufferGeometry();for(const k in A)g.setAttribute(k,A[k]);g.setIndex(new T.BufferAttribute(ix.subarray(s,s+c),1));const G=new T.Group(),a=new T.Mesh(g,mat),e=new T.Mesh(g,mat.ink);a.frustumCulled=e.frustumCulled=false;e.renderOrder=-1;G.add(a,e);G.geo=g;return G};
 const out={mat,tx,H,root:mk(...(H.main||[0,ix.length])),sub:{}};for(const k in H.subs||{})out.sub[k]=mk(...H.subs[k]);return out}

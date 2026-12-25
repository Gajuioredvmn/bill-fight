// 手繪特效：爆炸、大字、箭頭提示、筆刷，都畫在畫面最上層
import POS from './fx.json'; import {S,clamp,ease,proj,mix} from './stage.js';
let cv,x,im,D=1,on=false;const L=[];export const FONT="'RG','NB','KT','Reggae One',sans-serif";export const FX={size:1,list:L,off:false};
export async function initFx(c){cv=c;x=c.getContext('2d');im=new Image();im.src=S.base+'fx.webp';await im.decode();resizeFx()}
export function resizeFx(){D=Math.min(2,devicePixelRatio||1);cv.width=innerWidth*D;cv.height=innerHeight*D;FX.size=Math.min(innerWidth/390,innerHeight/720,1.5);FX.size=Math.max(.78,FX.size)}
export function sprite(n,px,py,s=1,r=0,a=1,c=x,fx=1,fy=1){const q=POS[n];if(!q)return;c.save();c.globalAlpha=a*c.globalAlpha;c.translate(px,py);c.rotate(r);c.scale(s*fx,s*fy);c.drawImage(im,q[0],q[1],q[2],q[3],-q[2]/2,-q[3]/2,q[2],q[3]);c.restore()}
export const sheet=()=>im;export const pos=POS;
const add=o=>{o.t=0;o.s0=o.s;L.push(o);if(L.length>70)L.shift();return o};
export function burst(p,o={}){const z=FX.size;add({k:'b',n:o.n||['burst0','burst1','burst2'][Math.random()*3|0],x:p.x,y:p.y,s:(o.s||.62)*z,r:Math.random()*6,life:o.life||.26});if(o.spark!==0)for(let i=0;i<(o.spark||5);i++){const a=Math.random()*6.28,v=(260+Math.random()*260)*z;add({k:'p',n:'spark',x:p.x,y:p.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-60,g:500,s:(.18+Math.random()*.22)*z,r:a,vr:6,life:.42+Math.random()*.2})}}
export function part(n,p,v,o={}){return add({k:'p',n,x:p.x,y:p.y,vx:v[0]*FX.size,vy:v[1]*FX.size,g:o.g??0,s:(o.s||.5)*FX.size,r:o.r||0,vr:o.vr||0,life:o.life||.8,dl:o.dl||0,grow:o.grow||0,pop:1})}
// 大字：像看板上的手寫字
export function word(t,p,o={}){return add({k:'w',str:t,x:p.x,y:p.y,vx:(o.vx||0)*FX.size,vy:(o.vy??-40)*FX.size,s:(o.s||44)*FX.size,r:o.r??((Math.random()-.5)*.22),c:o.c||'#ffe552',c2:o.c2||'#ffa21f',o:o.o||'#8a120c',o2:o.o2??'#fff3d6',life:o.life||.75,hold:o.hold,shake:o.shake||0,bg:o.bg,bgs:o.bgs||1,dl:o.dl||0,vert:o.vert,in:o.in||.10,out:o.out||.16,id:o.id})}
export function kill(id){for(let i=L.length-1;i>=0;i--)if(L[i].id===id)L.splice(i,1)}
export function ring(p,o={}){add({k:'r',x:p.x,y:p.y,s:(o.s||1)*FX.size,life:o.life||.32,r:Math.random()*6})}
export function clearFx(){L.length=0;H.length=0}
const cache=new Map();
function glyph(t,s,o){const key=t+'|'+Math.round(s)+o.c+o.c2+o.o+o.o2;let g=cache.get(key);if(g)return g;const c=document.createElement('canvas'),q=c.getContext('2d');const px=Math.round(s*D),f=`${px}px ${FONT}`;q.font=f;const w=Math.ceil(q.measureText(t).width+px*.7),h=Math.ceil(px*1.7);c.width=w;c.height=h;q.font=f;q.textAlign='center';q.textBaseline='middle';q.lineJoin='round';if(o.o2){q.strokeStyle=o.o2;q.lineWidth=px*.36;q.strokeText(t,w/2,h/2)}q.strokeStyle=o.o;q.lineWidth=px*.20;q.strokeText(t,w/2+px*.02,h/2+px*.035);const gr=q.createLinearGradient(0,h/2-px*.5,0,h/2+px*.5);gr.addColorStop(.15,o.c);gr.addColorStop(.9,o.c2);q.fillStyle=gr;q.fillText(t,w/2,h/2);q.globalCompositeOperation='source-atop';q.globalAlpha=.22;q.fillStyle='#fff';for(let i=0;i<9;i++){q.beginPath();const y=h/2-px*.42+Math.random()*px*.5,xx=Math.random()*w;q.ellipse(xx,y,px*(.12+Math.random()*.25),px*.022,-.25,0,7);q.fill()}g={c,w:w/D,h:h/D};if(cache.size>90)cache.delete(cache.keys().next().value);cache.set(key,g);return g}
// ---- 提示（每一格重畫）----
const H=[];export function hint(o){H.push(o)}
const ROT={L:0,R:Math.PI,U:Math.PI/2,D:-Math.PI/2};
export function drawFx(dt){const n=L.length+H.length+(S.strip?1:0);if(!n&&!on)return;x.setTransform(D,0,0,D,0,0);x.clearRect(0,0,S.w,S.h);on=n>0;
 if(S.strip&&S.strip.h>.004){const s=S.strip,a=S.h*s.y,b=S.h*(s.y+s.h);for(const y of[a,b]){x.drawImage(im,POS.strokeK[0],POS.strokeK[1]+30,POS.strokeK[2]*.72,60,-20,y-6*FX.size,S.w+60,12*FX.size)}}
 for(const h of H){const z=FX.size*(h.s||1),a=h.a??1,p=h.p,w=h.w;if(h.k==='hold'){sprite('palm',h.x,h.y+Math.sin(S.t*9)*3*z,.62*z*(1+.06*Math.sin(S.t*9)),0,a)}else{const dx=h.k==='L'?-1:h.k==='R'?1:0,dy=h.k==='U'?-1:h.k==='D'?1:0,b=(w?0:Math.abs(Math.sin(S.t*11)))*10*z,e=w?.72+.28*p:1.02;sprite(w?'arrowG':'arrow',h.x+dx*b,h.y+dy*b,.50*z*e,ROT[h.k],a*(w?.35+.6*p:1))}}H.length=0;
 for(let i=L.length-1;i>=0;i--){const o=L[i];if(o.dl>0){o.dl-=dt;continue}o.t+=dt;const u=o.t/o.life;if(u>=1&&!o.hold){L.splice(i,1);continue}
  if(o.k==='b'){const s=o.s*(u<.25?mix(.45,1.08,u/.25):1.08-.12*(u-.25));sprite(o.n,o.x,o.y,s,o.r,u>.6?1-(u-.6)/.4:1)}
  else if(o.k==='p'){o.vy+=o.g*dt;o.x+=o.vx*dt;o.y+=o.vy*dt;o.r+=(o.vr||0)*dt;const s=o.s*(o.pop?Math.min(1,o.t/.08):1)*(1+(o.grow||0)*u);sprite(o.n,o.x,o.y,s,o.r,u>.65?1-(u-.65)/.35:1)}
  else if(o.k==='r'){sprite('ring',o.x,o.y,o.s*mix(.3,1.25,ease.o(u)),o.r,1-u)}
  else if(o.k==='w'){o.x+=o.vx*dt;o.y+=o.vy*dt;o.vy*=Math.exp(-3*dt);o.vx*=Math.exp(-3*dt);const sc=o.t<o.in?mix(1.9,1,ease.o(o.t/o.in)):1+.03*Math.sin(o.t*20)*Math.max(0,1-o.t*3),left=o.hold?1e9:o.life-o.t,al=(left<o.out?left/o.out:1)*Math.min(1,o.t/(o.in*.6)),sx=o.shake?(Math.random()-.5)*o.shake:0;x.save();x.globalAlpha=Math.max(0,al);x.translate(o.x+sx,o.y);x.rotate(o.r);x.scale(sc,sc);const g=glyph(o.str,o.s,o);if(o.bg){const q=POS[o.bg],k=(g.w*1.22*o.bgs)/q[2],kw=Math.min(1,o.t/.12);x.drawImage(im,q[0],q[1],q[2]*kw,q[3],-g.w*.62*o.bgs,-g.h*.40,q[2]*k*kw,g.h*.80)}x.drawImage(g.c,-g.w/2,-g.h/2,g.w,g.h);x.restore()}}}

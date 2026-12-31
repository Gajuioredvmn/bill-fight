// 對打的畫面：把規則的事件變成演出
import {T,S,C,PO,LIT,ENV,v3,clamp,mix,ease,chr,set,prop,PR,Bills,proj,camTo,camCut,shake,base,blob,setBlob,evict,free,SURF,TB} from './stage.js';
import {rq} from './runcyc.js';
import {Actor,STY,ACT} from './actor.js'; import {Mine} from './mine.js'; import * as FXM from './fx.js'; import * as A from './audio.js'; import {SP} from './fight.js';
const {burst,part,word,ring,hint,FX}=FXM;const c3=(...a)=>new T.Color(...a);
export const LIGHT={def:{d:[-.45,.75,.62],k:[1.16,1.05,.90],m:[.86,.72,.70],s:[.44,.33,.50],r:[.35,.95,1.05],h:'#3a1a22',hz:[1.6,4.6,.42,.18],bg:'#1a0e14'},
 s1:{},s2:{k:[1.13,1.09,1.02],m:[.92,.82,.80],s:[.60,.47,.62],r:[1.05,.62,.80],h:'#ffd9a0',hz:[1.4,3.6,.30,.12]},s3:{k:[1.17,1.04,.84],m:[.88,.68,.62],s:[.46,.28,.40],r:[1.0,.72,.30],h:'#5a1418'},
 s4:{k:[1.15,1.06,.93],m:[.84,.74,.74],s:[.34,.38,.54],r:[.30,1.0,1.05],h:'#0f2c3a'},s5:{d:[-.25,.32,.90],k:[1.17,1.04,.88],m:[.82,.64,.64],s:[.38,.26,.40],r:[.60,.72,1.25],h:'#1c0c1c',hz:[1.3,3.6,.55,.22]},
 s6:{k:[1.18,1.02,.84],m:[.88,.66,.66],s:[.46,.26,.46],r:[1.1,.45,.75],h:'#3a1038',hz:[2.2,6.,.45,.1]},s7:{k:[1.10,1.05,.96],m:[.84,.75,.74],s:[.44,.38,.48],r:[.95,.90,.70],h:'#2a2018',hz:[1.4,3.4,.35,.25]},
 s8:{k:[1.17,1.05,.88],m:[.92,.74,.68],s:[.54,.36,.42],r:[1.1,.70,.38],h:'#6a2016',hz:[1.6,4.2,.30,.08]},s9:{k:[1.20,1.02,.78],m:[.78,.64,.68],s:[.32,.28,.48],r:[.45,.75,1.25],h:'#10131f',hz:[1.4,3.8,.50,.25]}};
const TRAY={s6:.034};const KIDP={s1:[.41,-1.18],s2:[.42,-1.02],s3:[.54,-1.62],s4:[.42,-1.10],s5:[.42,-1.05],s6:[.46,-1.25],s7:[.44,-1.02],s8:[.43,-1.10],s9:[-.42,-1.12]};
export function light(n){const l={...LIGHT.def,...(LIGHT[n]||{})};LIT.key.value.set(...l.d).normalize();LIT.keyC.value.setRGB(...l.k);LIT.mid.value.setRGB(...l.m);LIT.shade.value.setRGB(...l.s);LIT.rimC.value.setRGB(...l.r);ENV.haze.value.set(l.h);ENV.hz.value.set(...l.hz);S.bg=l.bg}
// 腰以下（站起來走的人才看得到）
// 腰以下：裙子一塊，兩隻小腿各一塊（膝蓋可以彎）
const SPL={};const split=n=>SPL[n]??=(()=>{const g=PR[n],P=g.attributes.position,I=g.index.array,B=[[],[],[]],lg=i=>P.getY(i)<-.405||Math.abs(P.getY(i)+.38)<.002;for(let i=0;i<I.length;i+=3){const t=[I[i],I[i+1],I[i+2]];B[t.every(lg)?(P.getX(t[0])+P.getX(t[1])+P.getX(t[2])>0?1:2):0].push(...t)}return B.map(ix=>{const q=new T.BufferGeometry();for(const k in g.attributes)q.setAttribute(k,g.attributes[k]);q.setIndex(ix);return q})})();
// 高跟鞋脫了：鞋子換成皮膚的顏色，鞋跟收進腳裡
let BARE=null;const bareG=n=>BARE??=(()=>{const g=PR[n],P=g.attributes.position.clone(),U=g.attributes.uv.clone();let sk=0;for(let i=0;i<P.count;i++)if(Math.abs(P.getY(i)+.38)<.002){sk=i;break}for(let i=0;i<P.count;i++){const y=P.getY(i),z=P.getZ(i),x=P.getX(i),c=x>0?.062:-.062,rr=Math.hypot(x-c,z-.012);if(y>-.50||Math.abs(y+.55)<.0015&&Math.abs(rr-.030)<.0015)continue;U.setXY(i,U.getX(sk),U.getY(sk));if(z<.004&&(y<-.575||Math.hypot(x-c,z+.012)<.0115&&Math.abs(y+.545)<.0015))P.setXYZ(i,c,-.55,.03)}return split(n).slice(1).map(q=>{const o=q.clone();o.setAttribute('position',P);o.setAttribute('uv',U);return o})})();
const KN=[.062,-.372,.012];
const lower=(a,n)=>{const r=a.root;if(n!=='lgY'){if(!r.userData.lg){r.userData.lg=prop(n);r.add(r.userData.lg)}return}if(!r.userData.lg){
 const G=new T.Group();G.name=n;const mk=g=>{const o=new T.Group();for(const m of[PR.mat,PR.mat.ink]){const q=new T.Mesh(g,m);q.frustumCulled=false;if(m!==PR.mat)q.renderOrder=-1;o.add(q)}return o};const S3=split(n);G.add(mk(S3[0]));G.userData.sh=[1,2].map(i=>{const x=i===1?KN[0]:-KN[0],p=new T.Group(),o=mk(S3[i]);p.position.set(x,KN[1],KN[2]);o.position.set(-x,-KN[1],-KN[2]);p.add(o);G.add(p);return p});r.userData.lg=G;r.add(G)}
 a.legs=r.userData.lg.userData.sh;a.lgp=null;a.bare=on=>a.legs.forEach((g,i)=>{const q=on?bareG(n)[i]:split(n)[i+1];for(const m of g.children[0].children)m.geometry=q});a.bare(0)};
// 腳跟著走：跑步用擺手的相位，其他時候看移動多快
const legs=(a,dt)=>{if(!a.legs||dt<=0)return;const p=a.pos,o=a.lgp??=p.clone(),dx=p.x-o.x,dz=p.z-o.z;o.copy(p);const v=Math.hypot(dx,dz)/dt,f=Math.sin(a.yaw)*dx+Math.cos(a.yaw)*dz<0?-1:1;let u,am;if(a.runU!=null){u=a.runU;a.lgu=u;am=1}else{a.lgu=(a.lgu||0)+f*Math.min(v,1.6)*dt*1.9;u=a.lgu;am=clamp((v-.05)/.5)*.62}a.lgA=mix(a.lgA||0,am,1-Math.exp(-14*dt));const A=a.lgA;
 a.legs.forEach((g,i)=>{const w=i?u+.5:u,th=rq(w,9)*A,sh=rq(w,10)*A;g.rotation.x=sh;g.position.y=KN[1]+(1-Math.cos(th))*.10;g.position.z=KN[2]-Math.sin(th)*.075})};
export class View{
 constructor(){this.ui={bar(){},sub(){},cmd(){}};this.learn={};this.hintMode=1;this.hs=0;this.slow=1;this.cd={};this.pile={B:0,R:0,y:0};this.wv=v3()}
 async open(d,o={}){this.d=d;this.noSun=0;const [st,ch,me,kd]=await Promise.all([set(o.set||d.set),chr(o.chr||d.id),chr(o.me||'me'),o.nokid?null:chr('kid')]);this.close();evict([o.set||d.set,o.chr||d.id,o.me||'me','kid']);light(o.set||d.set);this.set=st;S.sc.add(st.root);this.a=new Actor(ch,o.chr||d.id);this.m=new Mine(me);if((o.chr||d.id)==='yi')lower(this.a,'lgY');if(kd){this.k=new Actor(kd,'kid');const p=KIDP[o.set||d.set]||KIDP.s1;this.k.pos.set(p[0],-.26,p[1]);lower(this.k,'lgK');this.k.tp.copy(this.k.pos);this.k.yaw=this.k.tyaw=p[0]>0?-.32:.32;this.k.h.L.b.visible=this.k.h.R.b.visible=false}
  this.ty=TRAY[o.set||d.set]||0;this.g=new T.Group();S.sc.add(this.g);this.tray=prop('tray');this.tray.position.set(0,this.ty,.10);TB.cz=.2725;TB.b=.4475;TB.a=.70;SURF.tray=this.tray;SURF.sus=(o.set||d.set)==='s6';this.g.add(this.tray);if(PR.slip){const q=this.slip=prop('slip');q.position.set(0,.010,0);q.rotation.y=.22;this.tray.add(q)}if(!this.bB){this.bB=new Bills('cashB',130);this.bR=new Bills('cashR',130)}S.sc.add(this.bB.m,this.bR.m);this.bB.clear();this.bR.clear();this.pile={B:0,R:0};this.th=0;this.tb=blob();this.g.add(this.tb);this.sun=null;this.sunn=0;if(d.id==='hao')this.newSun(0,1);this.fly=[];this.dd=[];this.can=null;
  this.pals=[];if(o.pals){for(const i of[0,1]){const q=await import('./chr.js').then(m=>m.load('yi',S.base));const p=new Actor(q,'yi');lower(p,'lgY');p.pos.set(i?.34:-.34,-.95,-.56);p.tp.copy(p.pos);p.yaw=p.tyaw=i?-.42:.42;q.mat.uniforms.uTint.value.setRGB(...(i?[1.0,.80,.92]:[.80,.95,1.08]));const s=prop(i?'sun3':'sun1');p.g.add(s);p.sun=s;this.pals.push(p);p.show(false)}}
  camCut();PO.uDr.value=PO.uMono.value=PO.uSep.value=PO.uDk.value=PO.uHurt.value=PO.uFl.value=0;S.strip=null}
 close(){if(!this.a)return;S.sc.remove(this.set.root,this.g);this.a.dispose();this.m.dispose();this.k?.dispose();for(const p of this.pals||[]){p.dispose();free(p.c)}this.dec=null;this.a.put('L',null);this.a.put('R',null);this.pals=[];this.a=null;this.k=null;S.strip=null;FXM.clearFx()}
 bind(f){this.f=f;f.on=(k,d)=>{const h=this['on_'+k];if(h)h.call(this,d,f);this.ui.ev&&this.ui.ev(k,d,f)};return f}
 newSun(i,now){if(this.sun)this.g.remove(this.sun);this.sun=prop('sun'+(i%4));this.sunt=now?1:0;this.g.add(this.sun)}
 // ---- 小工具 ----
 tip(s,k=.12){const h=this.a.h[s];return this.wv.copy(h.P).addScaledVector(h.F,k)}
 scr(p,dy=0){const q=proj(p);q.y+=dy*FX.size;return q}
 stop(t){this.hs=Math.max(this.hs,t)}
 trayP(){return v3(this.tray.position.x,this.tray.position.y+.02,this.tray.position.z)}
 addBill(k,big){const b=k==='B'?this.bB:this.bR,t=this.trayP(),n=this.pile.B+this.pile.R;this.pile[k]++;const y=Math.min(.055,n*.0022);const e=new T.Euler(-Math.PI/2,0,(Math.random()-.5)*(k==='B'?1.0:1.6)+(k==='R'?Math.PI:0));const q=b.add(v3(t.x+(Math.random()-.5)*.035,t.y+y-.006,t.z+(Math.random()-.5)*.03),v3(),{keep:1,q:new T.Quaternion().setFromEuler(e),life:1e9,s:.92});q.off=[q.p.x-t.x,q.p.z-t.z];const L=b.a.filter(x=>x.keep);if(L.length>16){const o=L[0];b.a.splice(b.a.indexOf(o),1);this.pile[k]--}return q}
 scatter(k,n,p,dir,sp=1){const b=k==='B'?this.bB:this.bR;for(let i=0;i<n;i++)b.add(v3(p.x+(Math.random()-.5)*.05,p.y+Math.random()*.03,p.z+(Math.random()-.5)*.05),v3((dir[0]+(Math.random()-.5)*.9)*sp,(dir[1]+Math.random()*.8)*sp,(dir[2]+(Math.random()-.5)*.9)*sp))}
 blowPile(k,sp=1.6){const b=k==='B'?this.bB:this.bR;for(const q of b.a)if(q.keep){q.keep=0;q.life=1.6+Math.random();q.t=0;const t=this.trayP();q.v.set((q.p.x-t.x)*14+(Math.random()-.5)*1.4,.9+Math.random()*1.2,(q.p.z-t.z)*10-.5*Math.random()).multiplyScalar(sp);q.w.set((Math.random()-.5)*14,(Math.random()-.5)*14,(Math.random()-.5)*10)}this.pile[k]=0}
 say(who,key,o={}){const n=performance.now(),k=who+key;if(o.cd&&n<(this.cd[k]||0))return 0;const d=A.v(who,key,o);if(d)this.cd[k]=n+(o.cd||0)*1000;return d}
 his(key,o={}){return this.say(this.d.voice||this.d.id,key,{ch:'foe',...o})}
 my(key,o={}){return this.say('me',key,{ch:'me',pr:o.pr||0,nosub:o.sub?0:1,...o})}
 // ---- 事件 ----
 on_roundstart(){this.pile={B:0,R:0};this.bB.a=this.bB.a.filter(b=>!b.keep);this.bR.a=this.bR.a.filter(b=>!b.keep);this.a.hs='L';PO.uSep.value*=1;this.a.tp.set(0,this.a.st.y,-.34);this.a.tyaw=0}
 on_state(e,f){if(e.st==='stun'){camTo(v3(0,.475,.76),v3(0,.20,-.22),null,7)}else if(e.st==='act'){camTo(null,null,null,3)}else if(e.st==='win')camTo(v3(0,.49,.84),v3(0,.20,-.24),null,6);else if(e.st!=='sp')camTo(null,null,null,4.5);if(e.st==='guard')A.s('cover',{v:.5})}
 on_act(e){const r=Math.random();if(r<.62)this.his('idle',{cd:4,gap:.4});else if(r<.72)this.say('kid','idle',{ch:'kid',cd:14})}
 on_wind(a){const s=a.side==='L'?-1:1;if(a.type==='H'){this.his('heavy',{cd:2,pr:1});A.s('drag',{v:.6})}else if(a.type==='S')this.his('stuff',{cd:1.2,pr:1})||this.his('atk',{cd:1.2});else if(a.type==='E')this.his('feed',{pr:1});else if(a.type==='D')this.his('dish',{cd:1.5,pr:1});else if(a.type==='I'){A.s('tok',{v:.5})}else if(a.fe&&Math.random()<.35)this.his('feint',{cd:4});else if(Math.random()<.7)this.his('atk',{cd:1.1});A.s(a.type==='I'?'breath':'rustle',{v:.35,p:s*.4})}
 on_go(a){const s=a.side==='L'?-1:1;A.s(a.type==='I'?'iai':'whoosh',{v:a.fe?.35:.6,p:s*.4});if(a.type==='I'&&!a.fe){PO.uFl.value=.22;const p=this.scr(this.tip(a.side==='L'?'R':'L'));part('spark',p,[0,0],{s:1.1,life:.18,grow:.8})}}
 on_glance(d){A.s('tick',{v:.8});this.gl=.26;this.gs=d.side}
 contact(a){const s=a.pal?null:a.side==='L'?'R':'L';if(!s){const p=this.pals[a.side==='L'?0:1]||this.a;const h=p.h[a.side==='L'?'L':'R'];return v3().copy(h.P).addScaledVector(h.F,.10)}const h=this.a.h[s];return v3().copy(h.P).addScaledVector(h.F,a.type==='S'?.12:.085)}
 on_parry({a,q,last,combo},f){const pf=q==='perfect',sd=a.side==='L'?-1:1,hs=a.side==='L'?'R':'L',p=this.contact(a),ac=this.a;ac.hs=hs;this.learn[a.type]=(this.learn[a.type]||0)+1;if(a.trick)this.learn.tI=(this.learn.tI||0)+1;const go=()=>{const z=this.scr(p);
   if(a.type==='W'){word(pf?'牽住！':'牽到了',{x:z.x,y:z.y-70*FX.size},{s:pf?46:34,c:'#ffd0dc',c2:'#ff7f9f',o:'#7a1c3a'});for(let i=0;i<4;i++)part('spark',z,[(Math.random()-.5)*160,-120-Math.random()*120],{s:.32,g:120});A.s('soft',{v:.9});this.my('gentle',{cd:2.5});setTimeout(()=>this.his('hold',{cd:2,pr:1}),420);return}
   if(a.type==='E'){word(pf?'啊姆！':'咬到了',{x:S.w/2,y:S.h*.56},{s:pf?54:38});A.s('crunch',{});this.my('eat',{cd:2});this.eat=1;return}
   const snd=pf?'slapP':'slap';if(a.type==='S')A.s('push',{v:1}),A.s(snd,{v:.45});else if(a.type==='G')A.s('dodge',{v:1});else if(a.type==='H')A.s('boom',{v:1});else A.s(snd,{v:1,r:1+Math.min(6,combo)*.02});
   burst(z,{s:pf?.66:.46,spark:pf?8:3,life:pf?.22:.18});if(pf){word(a.type==='S'?'推！':a.type==='G'?'閃！':a.type==='H'?'頂住！':this.pick(['啪！','啪！','碰！']),{x:z.x+sd*24*FX.size,y:z.y-62*FX.size},{s:58,r:sd*.12});PO.uFl.value=Math.max(PO.uFl.value,.30);C.punch=1;shake(.62);PO.uPu.value=.32}else{word(a.type==='G'?'閃':a.type==='S'?'推':'拍',{x:z.x+sd*20*FX.size,y:z.y-46*FX.size},{s:36,c:'#fff3d6',c2:'#ffd58a',life:.5});shake(.32)}
   if(!a.pal){ac.fling(hs,pf?1.15:.8,a.type==='S'?[.3,.9,-.5]:a.type==='G'?[.2,.5,-.3]:[1,.62,-.12]);ac.jolt={t:0,a:(pf?1:.55)*({bo:.25,lin:.7,hao:.7,nv:.8}[this.d.id]||1),d:-sd}}
   const n=pf?3:1,bl=STY[this.d.id]?.cash;if(a.type==='S'){const e=prop('env');e.position.copy(p);e.userData={v:v3((Math.random()-.5)*.7,2.1,-1.5),w:v3(-9,3,(Math.random()-.5)*8),t:0};this.g.add(e);this.fly.push(e);this.scatter('R',pf?3:1,p,[0,1.2,-1.0],1.1)}else if(bl==='phoneS'){if(last)this.jug=1}else if(a.type!=='G')this.scatter(this.d.id==='nv'?'B':'R',a.type==='H'?12:n,p,[sd*1.6,1.1,-.3],1.1);
   if(this.d.id==='hao'&&pf&&this.sun&&this.sunt>=1){this.sunFly(sd)}if(this.k){this.k.wince=.5}if(last){const v=this.his('hit',{pr:2,cd:.6});if(!v)A.s('ouch',{v:0})}else if(Math.random()<.5)this.my('slap',{cd:1.4})};
  this.stop(pf?.125:.07);if(a.type==='S'){this.m.push(p,go);this.hs=Math.max(this.hs,pf?.12:.08)}else if(a.type==='G'){this.m.dodge();setTimeout(go,40)}else if(a.type==='H'){this.m.mode='rest';this.m.pay2?.call(this.m,go);this.a.ex.stack=null}else if(a.type==='W')this.m.grab(p,go);else if(a.type==='E')go();else this.m.slap(a.side,p,{hit:go})}
 pick(a){return a[Math.random()*a.length|0]}
 sunFly(sd){const s=this.sun;this.sun=null;this.sunt=0;s.userData={v:v3(sd*1.3,1.7,.7),w:v3(6,9*sd,4),t:0};this.fly.push(s);this.sunn++;setTimeout(()=>{if(this.a&&this.d.id==='hao'&&!this.sun&&!this.noSun)this.newSun(this.sunn)},1500)}
 on_early(a){const s=a.side||'L',sd=s==='L'?-1:1;this.m.slap(s,null);const z=this.scr(v3(sd*.13,.16,.10));word('早了',z,{s:30,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c',life:.5});A.s('miss',{v:.7})}
 on_whiff(d){const s=d.side||'L',q=this.f&&this.f.As.find(a=>!a.fe&&'LRI'.includes(a.type)&&(a.type!=='I'||a.look&&(!a.trick||a.g2))&&a.side!==s);if(q){this.back(q);word('是另一邊',{x:S.w/2,y:S.h*.50},{s:30,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c',life:.7})}this.m.slap(s,null);A.s('miss',{v:.5})}
 // 失手了：這一種的提示再給兩次
 back(a){const L=this.learn;if(L[a.type]>2)L[a.type]=2;if(a.trick)L.tI=Math.min(L.tI||0,1)}
 on_ghost(d){this.m.slap(d.side,null);word('疊影',this.scr(v3((d.side==='L'?-1:1)*.13,.2,.0)),{s:32,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c'});A.s('miss',{})}
 on_fooled(a){const p=this.contact(a),sd=a.side==='L'?-1:1;this.stop(.09);this.m.slap(a.side,p,{hit:()=>{const z=this.scr(p);burst(z,{n:'burstB',s:.7,spark:0});word('假的！',{x:z.x,y:z.y-60*FX.size},{s:46,c:'#e8f8ff',c2:'#7cc6ea',o:'#1c3c5c',r:sd*.1});A.s('fool',{});this.his('ok',{cd:3})||this.his('idle',{cd:3})}});this.learn.fe=Math.min(this.learn.fe||0,1);word('空手的不要拍',{x:S.w/2,y:S.h*.50},{s:28,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c',life:1});this.foolN=(this.foolN||0)+1;if(this.foolN<=2)this.say('kid',this.d.id==='qi'?'tip2':'tip1',{ch:'kid',pr:2})}
 on_feintend(a){if((this.learn.fe=(this.learn.fe||0)+1)<=2)word('空手，不用理',this.scr(this.tip(a.side==='L'?'R':'L'),-40),{s:22,c:'#fff',c2:'#dfe8ee',life:.9})}
 on_land(a,f){this.back(a);if(this.hintMode&&(a.type==='I'||a.type==='L'||a.type==='R'))word(a.type==='I'?`他看${a.side==='L'?'左':'右'}邊`:`錢在${a.side==='L'?'左':'右'}邊的手`,{x:S.w/2,y:S.h*.50},{s:29,c:'#ffe9c0',c2:'#ffc07a',o:'#4a0c14',life:1.1});const sd=a.side==='L'?-1:1,p=this.trayP();PO.uHurt.value=.55;const t=a.type;
  if(t==='S'){const e=this.a.h[a.side==='L'?'R':'L'];this.throwEnv(v3().copy(e.P).addScaledVector(e.F,.12),v3(sd*.10,-.04,.62));word('塞！',{x:S.w/2+sd*70*FX.size,y:S.h*.66},{s:56,c:'#ffd9d0',c2:'#ff7a5c',o:'#4a0c14'});A.s('stuff',{});shake(.5)}
  else if(t==='G'){word('抓到！',{x:S.w/2+sd*80*FX.size,y:S.h*.60},{s:46,c:'#ffd9d0',c2:'#ff7a5c'});A.s('grab',{});shake(.6);this.caught=.8}
  else if(t==='E'){word('吃！',{x:S.w/2,y:S.h*.5},{s:60,c:'#ffd9d0',c2:'#ff7a5c'});A.s('crunch',{});shake(.4)}
  else{const n=t==='H'?6:1;for(let i=0;i<n;i++)this.addBill(this.d.id==='nv'?'R':'R');const z=this.scr(p);burst(z,{n:'burstB',s:t==='H'?1.0:.66,spark:2});word(this.d.id==='qi'?'嗶！':this.d.id==='nv'?'免費！':t==='H'?'通通！':'付！',{x:z.x,y:z.y-70*FX.size},{s:t==='H'?68:54,c:'#e8f8ff',c2:'#6fc0e8',o:'#142c4c',r:-sd*.1});A.s(this.d.id==='qi'?'beep':t==='H'?'boom':'cash',{});shake(t==='H'?.8:.45)}
  if(Math.random()<.55)this.my('ow',{cd:3});setTimeout(()=>this.his('ok',{pr:1,cd:1.5}),220);if(this.k){this.k.serve=1.1;if(Math.random()<.3)setTimeout(()=>this.say('kid','got',{ch:'kid',cd:9}),900)}this.dmgN=(this.dmgN||0)+1;const tk={qi:'tip2',jiu:'tip4',lin:'tip5',hao:'tip6',bo:'tip7',ma:'tip8',nv:'tip9'}[this.d.id];if(tk&&this.dmgN===2)setTimeout(()=>this.say('kid',tk,{ch:'kid',pr:3}),1300)}
 throwEnv(a,b){const e=prop('env');this.g.add(e);e.position.copy(a);e.userData={a,b,t:0,d:.26};this.dd.push(e)}
 on_pay({c,i,n},f){const s=f.M.hand;this.learn.U=(this.learn.U||0)+1;this.m.pay(s,()=>{this.addBill('B');const p=this.trayP(),z=this.scr(p);burst(z,{s:.34+Math.min(5,i)*.06,spark:2,life:.2});A.s('pay',{v:.9,r:1+Math.min(6,i)*.075});C.punch=Math.max(C.punch,.35);shake(.22);if(c==='stun')word(['一張','兩張','三張','四張','五張','六張'][i]||'再來',{x:z.x+((i%2)*2-1)*62*FX.size,y:z.y-34*FX.size-i*13*FX.size},{s:30+i*3,life:.55,vy:-70})});if(i===0||Math.random()<.4)this.my('pay',{cd:.7})}
 on_slam(){setTimeout(()=>{if(!this.a)return;this.m.pay2(()=>{const p=this.trayP(),z=this.scr(p);for(let i=0;i<3;i++)this.addBill('B');this.blowPile('R',1);burst(z,{s:1.05,spark:10});A.s('slam',{});shake(.75);C.punch=1;PO.uPu.value=.45;ring(z,{s:1.6});if(this.k)this.k.wince=.6})},90)}
 on_blocked(d){const s=this.bk=this.bk==='L'?'R':'L';this.m.block(s,()=>{const z=this.scr(v3(0,.10,.14));burst(z,{n:'burstB',s:.42,spark:0});word(d.dish?'被菜擋住':'蓋住了',{x:z.x,y:z.y-44*FX.size},{s:28,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c',life:.55});A.s('bump',{})});this.his('block',{cd:3.5,pr:1})}
 on_unguard(d){const p=v3((d.side==='L'?-1:1)*.045,.09,.06);this.stop(.06);this.m.slap(d.side,p,{hit:()=>{const z=this.scr(p);burst(z,{s:.5,spark:3});word('掀開！',{x:z.x,y:z.y-52*FX.size},{s:36});A.s('slap',{v:.8});this.a.jolt={t:0,a:.5,d:d.side==='L'?1:-1};shake(.3)}})}
 on_duck(){this.m.dodge();A.s('dodge',{v:.5})}
 on_unfilial(d){this.m.slap(d.side,v3((d.side==='L'?-1:1)*.13,.10,.02),{hit:()=>{const z=this.scr(v3((d.side==='L'?-1:1)*.13,.12,0));word('不孝！',{x:S.w/2,y:S.h*.40},{s:72,c:'#ffd9d0',c2:'#ff4a3a',o:'#3a0408',life:1.1,shake:4});A.s('gasp',{});A.s('slap',{v:.5});shake(.5)}});this.his('slapped',{pr:3});setTimeout(()=>this.say('crowd','boo',{ch:'crowd',cd:3}),450);if(!this.unf){this.unf=1;setTimeout(()=>this.say('kid','tip8',{ch:'kid',pr:3}),1500)}}
 on_dish(a){const n=this.f.dishes,d=prop('dish'+(a.id%4));d.position.set((Math.random()-.5)*.03,this.ty+.022+(n-1)*.045,.10+(Math.random()-.5)*.02);d.userData={t:0,y:d.position.y};this.g.add(d);this.dishM=this.dishM||[];this.dishM.push(d);A.s('dish',{});shake(.3);const z=this.scr(d.position);word('招待！',{x:z.x,y:z.y-56*FX.size},{s:42,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c'})}
 on_undish(d){const sd=d.side==='L'?-1:1,q=(this.dishM||[]).pop();this.m.slap(d.side,v3(sd*.03,.07,.12),{hit:()=>{A.s('plate',{});const z=this.scr(v3(0,.06,.1));burst(z,{s:.4,spark:2})}});if(q){q.userData={v:v3(sd*1.9,.35,-.1),w:v3(0,3*sd,-2*sd),t:0};this.fly.push(q)}}
 on_flash(d){PO.uFl.value=1;A.s('shutter',{});this.his('sp',{pr:2,force:1})}
 on_special({n},f){const L={lace:'sp',toilet:'sp',hug:'sp',drink:'drink',calc:'sp',cut:'cut',spin:'sp',cry:'cry',mem:'mem',hanky:'hanky',dish:'dish',shutter:'ult',notify:'ult'}[n];if(L)this.his(L,{pr:3,force:1});if(n==='toast')this.say('nar','eyetoast',{ch:'foe',pr:3});if(n==='dark')this.say('nar','eyeult',{ch:'foe',pr:3});const tl={toilet:['tip3',900]}[n];if(tl&&!(this.learn['x'+n]))setTimeout(()=>this.say('kid',tl[0],{ch:'kid',pr:3}),tl[1]);this.learn['x'+n]=(this.learn['x'+n]||0)+1;this.ui.cmd(n);if(n==='toast'){this.m.mode='toast'}if(n==='lace')A.s('zip',{});if(n==='toilet')this.walkOn()}
 on_foeult(){this.ultN=1.5;PO.uSp.value=.8;A.s('ultfoe',{});shake(.6);const L=this.d.id;if(L!=='bo'&&L!=='ma')this.his('ult',{pr:4,force:1});if(L==='lin')this.mono=9;if(L==='yi'){for(const p of this.pals){p.show(true);p.tp.y=-.30;p.pk=5}setTimeout(()=>this.say('pal','come',{ch:'pal'}),500)}word(this.d.film,{x:S.w/2,y:S.h*.30},{s:Math.min(60,300/this.d.film.length),life:1.3,shake:3,bg:'strokeR',c:'#fff6dc',c2:'#ffe08a'})}
 on_bump(){A.s('boom',{});word('叩！',this.scr(v3(0,.12,-.2)),{s:70});shake(.7);this.his('hit',{pr:3,force:1})}
 on_walk(){this.walk=1}
 walkOn(){}
 on_caught(){A.s('caught',{});word('抓到了！',{x:S.w/2,y:S.h*.36},{s:62});this.his('caught',{pr:4,force:1});shake(.5);this.walk=0}
 on_toiletpaid(){word('付好了～',{x:S.w/2,y:S.h*.36},{s:54,c:'#e8f8ff',c2:'#6fc0e8',o:'#142c4c'});A.s('cash',{});this.his('win',{pr:4,force:1});this.walk=0;PO.uHurt.value=.7}
 on_decoy(){word('認錯人！',{x:S.w/2,y:S.h*.5},{s:46,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c'});this.say('yi','decoy',{ch:'pal',pr:3});A.s('fool',{})}
 on_drunk(){A.s('gulp',{})}
 on_key({k}){A.s('key',{r:.9+k*.08});word(['1','÷','2','＝'][k-1]||'0',this.scr(this.tip(this.f.S?.side==='L'?'R':'L'),-50),{s:30,c:'#dfffd8',c2:'#8fe07a',o:'#14301a',life:.5})}
 on_equal(){this.his('eq',{pr:4,force:1});A.s('equal',{});word('一人一半',{x:S.w/2,y:S.h*.46},{s:56,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c',life:1.1});shake(.4);PO.uFl.value=.4}
 on_uncalc({q,side}){const p=v3((side==='L'?-1:1)*.10,.17,.05);this.stop(.1);this.a.hs=side==='L'?'R':'L';this.m.slap(side,p,{hit:()=>{const z=this.scr(p);burst(z,{s:q==='perfect'?.9:.6});word('歸零！',{x:z.x,y:z.y-62*FX.size},{s:50});A.s('slapP',{});A.s('key',{r:.6});this.a.fling(this.a.hs,1);shake(.5);const c=prop('calc');c.position.copy(p);c.userData={v:v3((side==='L'?-1:1)*1.4,1.5,.3),w:v3(7,5,8),t:0};this.g.add(c);this.fly.push(c)}})}
 on_cut(){A.s('tear',{});word('撕——',{x:S.w/2,y:S.h*.40},{s:52,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c'})}
 on_spin(){A.s('spin',{})}
 on_spinpay({pf}){this.learn.sp=(this.learn.sp||0)+1;this.m.pay(this.f.M.hand,()=>{this.addBill('B');const z=this.scr(this.trayP());burst(z,{s:pf?.8:.5});if(pf)word('剛好！',{x:z.x,y:z.y-56*FX.size},{s:46});A.s('pay',{r:pf?1.3:1});shake(.3)})}
 on_spinmiss(){this.m.pay('R',null);word('轉走了',{x:S.w/2,y:S.h*.60},{s:30,c:'#e8f8ff',c2:'#8fd0ec',o:'#1c3c5c',life:.5});A.s('miss',{})}
 on_spinhis(){this.addBill('R');A.s('cash',{v:.5})}
 on_clink({i}){A.s('clink',{r:1-i*.08});word(['低一點','再低','更低'][i],{x:S.w/2,y:S.h*.36},{s:44})}
 on_toastfail(d){A.s('fail',{});word(d.table?'敲到桌子':'輸了禮數',{x:S.w/2,y:S.h*.36},{s:46,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c',life:1});PO.uHurt.value=.5;this.m.mode='rest';this.m.stop()}
 on_toastwin(){this.m.mode='rest';this.m.stop();A.s('clink',{});this.say('nar','eyehit',{ch:'foe',pr:4});word('晚輩敬您',{x:S.w/2,y:S.h*.36},{s:52});}
 on_layer({i}){A.s('cloth',{r:1+i*.05});this.his('hanky',{cd:1.6});word(['一層','兩層','三層','四層','五層','六層'][i-1]||'還有',this.scr(v3(-.06,.2,.02)),{s:28,c:'#fff',c2:'#f3e6cf',life:.6})}
 on_candy(){this.his('candy',{pr:3,force:1});A.s('pop',{})}
 on_eatcandy(){this.my('eat',{pr:2});A.s('crunch',{});word('甜！',{x:S.w/2,y:S.h*.5},{s:50,c:'#ffd0dc',c2:'#ff7f9f',o:'#7a1c3a'})}
 on_comfort(){this.m.mode='rest';this.his('hold',{pr:4,force:1});A.s('soft',{});word('不哭不哭',{x:S.w/2,y:S.h*.42},{s:46,c:'#ffd0dc',c2:'#ff7f9f',o:'#7a1c3a'})}
 on_crymore(){A.s('gasp',{});word('哇——',{x:S.w/2,y:S.h*.36},{s:60,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c'});shake(.4)}
 on_mem(){this.memT=1;this.memI=0;this.memN=.2}
 on_shutter(){A.s('shutterdoor',{});shake(.6)}
 on_tight(){}
 on_struggle(){A.s('strain',{});this.my('hold',{pr:2,cd:2});this.m.mode='brace'}
 on_gauge(){A.s('gauge',{})}
 on_ult(d,f){this.ultT=0;this.my('ult',{pr:9,force:1,sub:1});A.s('ultme',{});this.m.mode='rest';PO.uSp.value=1;camTo(v3(.0,.40,.98),v3(0,.26,-.3),70,9,-.05);this.a.over=null;this.slowT=.62;this.m.ult(()=>{const p=this.trayP(),z=this.scr(p);PO.uFl.value=1;shake(1);C.punch=1;PO.uPu.value=.6;burst(z,{s:1.5,spark:16,life:.4});A.s('slam',{});A.s('boom',{});this.blowPile('R',1.6);this.scatter('B',46,p,[0,2.2,-.2],1.5);for(let i=0;i<8;i++)this.addBill('B');ring(z,{s:2.6,life:.5});camTo(v3(0,.47,.80),v3(0,.2,-.2),null,8);this.a.jolt={t:0,a:1.2,d:1};if(this.d.id==='hao'&&this.sun)this.sunFly(1);if(this.k)this.k.wince=1});word('這攤，我的！',{x:S.w/2,y:S.h*.33},{s:58,life:1.5,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',r:-.06,shake:2})}
 on_nullskill(){this.his('sp',{pr:5,force:1});A.s('fail',{});word('看過了',{x:S.w/2,y:S.h*.4},{s:46,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c'})}
 on_skill({id},f){A.s('skill',{});const n={ade:'我錢包呢？',qi:'嗶！',yi:'去一下洗手間',jiu:'收好收好',lin:'一人一半',hao:'整疊！',bo:'……',ma:'你看不起我'}[id];word(n,{x:S.w/2,y:S.h*.34},{s:n.length>5?42:54,bg:'strokeY',c:'#2a0c12',c2:'#5a1420',o:'#fff6dc',o2:null,life:1.1});if(id==='yi')this.gone=2.4;if(id==='hao'){shake(.9);A.s('slam',{});this.m.pay2(()=>{})}if(id==='qi'){PO.uFl.value=.3;A.s('beep',{});this.addBill('B')}if(id==='jiu')this.throwEnv(v3(0,.12,.35),v3(0,.05,-.28));if(id==='bo')this.stare=1}
 on_ghostpay(a){word('人呢？',{x:S.w/2,y:S.h*.5},{s:40,c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c'});A.s('miss',{})}
 on_spam(){PO.uHurt.value=.3;A.s('beep',{v:.7})}
 on_banner(){A.s('notify',{r:.95+Math.random()*.2})}
 on_unbanner(d){A.s('swipe',{});this.m.slap(d.side,null)}
 on_timeup(){this.his('time',{pr:9,force:1});A.s('fail',{})}
 on_win(){this.end='win'}on_lose(){this.end='lose'}
 // ---- 每一格 ----
 update(dt,f){const rdt=dt;if(this.slowT>0){this.slowT-=dt;dt*=.62}let ld=dt;if(this.hs>0){this.hs-=dt;ld=0}if(f&&f.freeze){ld=0;f.M.lock=Math.max(0,f.M.lock-rdt)}
  if(ld>0&&f&&f.update)f.update(ld);if(!this.a)return;const a=this.a,m=this.m;f=f||this.stub;
  const h=f.hold;if(h&&h.on&&f.As.some(x=>x.type==='H')&&m.mode==='rest')m.mode='brace';else if(m.mode==='brace'&&(!h||!h.on))m.mode='rest';m.strain=f.As?.some(x=>x.ph==='push');if(f.E.st==='sp'&&f.E.sp==='cry'&&h?.on)m.mode='hold';else if(m.mode==='hold')m.mode='rest';
  if(this.f?.M?.k==='caught'&&this.caught>0){this.caught-=dt}
  a.amp=A.amp('foe');a.sp=A.now('foe');if(ld>0)a.update(ld,f);m.foe=a;m.update(rdt);
  // 工讀生
  if(this.k){const k=this.k;k.amp=A.amp('kid');k.sp=A.now('kid');k.wince=Math.max(0,(k.wince||0)-rdt);k.serve=Math.max(0,(k.serve||0)-rdt);k.over=KID;k.fs=f;k.update(rdt,{E:{st:'act',t:S.t,dur:1},As:[]})}
  // 姊妹
  for(const [i,p] of (this.pals||[]).entries()){if(!p.g.visible||p===this.dec)continue;const at=(f.As||[]).filter(x=>x.pal&&(x.side==='L')===(i===0));p.over=at.length?null:PALIDLE;const q=at[0],w_=A.now('pal');p.sp=w_&&((w_.d*50|0)&1)===i?w_:null;p.amp=p.sp?A.amp('pal'):0;p.update(ld||1e-4,{E:{st:'pat',t:0,dur:1},As:q?[{...q,pal:0,palW:1,side:i===0?'L':'R',type:i===0?'L':'R'}]:[]});if(p.sun)this.wear(p,p.sun);if(!(f.E.st==='pat'&&f.po?.pal)&&!at.length){p.tp.y=-1.05;if(p.pos.y<-.92)p.show(false)}}
  // 盤子（豪哥轉盤）
  this.bB.hk=this.bR.hk=!this.tray.visible;const sp=f.E.st==='sp'?f.S:null;if(f.E.sp==='spin'){const th=sp.t/sp.T*Math.PI*2,r=.145;this.tray.position.set(Math.sin(th)*r,this.ty,.12+Math.cos(th)*r);this.sw=1}else if(this.sw){this.tray.position.lerp(this.wv.set(0,this.ty,.10),1-Math.exp(-8*rdt));if(this.tray.position.distanceTo(this.wv)<.002)this.sw=0}for(const b of[this.bB,this.bR])for(const q of b.a)if(q.keep&&q.off){q.p.x=this.tray.position.x+q.off[0];q.p.z=this.tray.position.z+q.off[1]}
  // 桌上的菜（老闆娘招待）
  for(const d of this.dishM||[]){const u=d.userData;if(u.t===undefined)continue;u.t+=rdt;d.position.y=(u.y||0)+Math.max(0,.04*Math.exp(-u.t*10)*Math.cos(u.t*30))}if((f.dishes||0)<(this.dishM?.length||0)&&f.dishes===0){for(const q of this.dishM.splice(0)){q.userData={v:v3((Math.random()-.5)*2.5,1.2,-.4),w:v3(3,2,4),t:0};this.fly.push(q)}}
  // 飛出去的東西
  for(let i=this.fly.length-1;i>=0;i--){const q=this.fly[i],u=q.userData;u.t+=rdt;u.v.y-=5.2*rdt;q.position.addScaledVector(u.v,rdt);q.rotation.x+=u.w.x*rdt;q.rotation.y+=u.w.y*rdt;q.rotation.z+=u.w.z*rdt;if(q.position.y<-1.2||u.t>2){this.g.remove(q);this.fly.splice(i,1)}}
  for(let i=this.dd.length-1;i>=0;i--){const q=this.dd[i],u=q.userData;u.t+=rdt;const k=clamp(u.t/u.d),e=ease.io(k);q.position.lerpVectors(u.a,u.b,e);q.position.y+=Math.sin(k*Math.PI)*.06;q.rotation.set(-1.2,0,.3*k);if(k>=1){this.g.remove(q);this.dd.splice(i,1)}}
  if(this.sun){this.sunt=Math.min(1,this.sunt+rdt*2.4);this.wear(a,this.sun,1-ease.o(this.sunt))}
  // 對手的特別道具
  this.extra(a,f,rdt);
  // 尿遁
  this.toilet(a,f,sp,rdt);
  for(const q of[this.a,...(this.pals||[])])if(q?.legs){legs(q,ld);if(ld>0)q.runU=null}this.bB.update(rdt);this.bR.update(rdt);
  // 後製
  const P=PO,z=(k,t,r)=>k.value+=(t-k.value)*(1-Math.exp(-r*rdt));z(P.uFl,0,13);z(P.uPu,0,9);z(P.uHurt,f.bar!==undefined&&f.bar<16&&!f.over?.28+.12*Math.sin(S.t*7):0,3.2);this.ultN=Math.max(0,(this.ultN||0)-rdt);if(this.ultT!==undefined)this.ultT+=rdt;z(P.uSp,(this.ultN>0||f.E.st==='ulted')?.8:0,f.E.st==='ulted'||this.ultN>0?20:6);z(P.uDr,f.fx?.drunk>0?1:f.E.sp==='hug'?.4:0,2.5);this.mono=Math.max(0,(this.mono||0)-rdt);z(P.uMono,this.mono>0?1:0,4);z(P.uSep,f.E.sp==='mem'?1:0,2.6);
  let dk=0;if(f.E.sp==='dark')dk=f.As.some(x=>x.ph==='go')?.30:.78;if(f.fx?.gone>0)dk=.2;z(P.uDk,dk,f.E.sp==='dark'?16:5);P.uC.value.set(.5,.52);C.troll=f.E.sp==='hug'?.20:C.troll===.20?0:C.troll;
  // 伯父的眼睛特寫
  const ia=this.d.iai&&(f.E.st==='pat'||f.E.sp==='dark')&&!f.over;if(ia){const e=a.at('eyeL',[-.034,.004,0]);const p=v3(e[0],e[1],e[2]);this.sk=Math.min(1,(this.sk||0)+rdt*7);S.strip={y:.118,h:.088*ease.o(this.sk),p:v3(p.x,p.y+.002,p.z+.62),l:p,f:3.9,bg:f.E.sp==='dark'?'#14080c':'#6a1218',hide:[this.g,m.g,this.set.root,...(this.k?[this.k.g]:[])]};this.gl=Math.max(0,(this.gl||0)-rdt)}else{this.sk=0;S.strip=null}
  if(this.memT&&f.E.sp==='mem'){this.memN-=rdt;if(this.memN<=0&&this.memI<4){this.memI++;this.memN=3.0;this.his('mem',{pr:4})}}else this.memT=0;
  if(this.eat>0){this.eat-=rdt*2.6;C.p.y-=Math.sin(clamp(1-this.eat)*Math.PI)*rdt*.9}
  if(this.gone>0){this.gone-=rdt;m.mode='away'}else if(m.mode==='away')m.mode='rest';
  this.hints(f,sp)}
 wear(a,s,up=0){const e=a.at('eyeL',[0,0,0]),r=a.at('eyeR',[0,0,0]);s.position.set((e[0]+r[0])/2,(e[1]+r[1])/2+.003+up*.10,(e[2]+r[2])/2+.044+up*.03);s.quaternion.copy(a.head.q);const w=a.c.lm.eyeL[0]-a.c.lm.eyeR[0];s.scale.setScalar(w/.0722*1.0);if(a.yaw)s.position.sub(a.root.position).applyAxisAngle(v3(0,1,0),a.yaw).add(a.root.position),s.quaternion.premultiply(new T.Quaternion().setFromAxisAngle(v3(0,1,0),a.yaw))}
 extra(a,f){const x=a.ex;const need=(k,n)=>{if(!this.xp)this.xp={};let q=this.xp[k];if(q&&q.name!==n){this.g.remove(q);q=null}if(n&&!q){q=prop(n);this.g.add(q)}this.xp[k]=q;return q};
  let q=need('stk',x.stack?'stackB':null);if(q){q.position.set(x.stack.x,Math.max(this.ty+.018,x.stack.y),x.stack.z);q.rotation.set(-Math.PI/2,0,Math.PI/2);q.scale.set(1,1.5,2.2)}
  q=need('jug',f.E.st==='stun'&&x.jug&&this.d.id==='qi'?'phoneP':null);if(q){q.position.set(x.jug[0],x.jug[1],x.jug[2]);q.rotation.set(x.jug[3],x.jug[3]*.4,x.jug[3]*.7)}if(f.E.st!=='stun')x.jug=null;
  q=need('hk',f.E.st==='sp'&&f.E.sp==='hanky'?x.hk:null);if(q){const h=a.h.R;this.wv.copy(h.P).addScaledVector(h.F,.095).addScaledVector(h.N,.035);q.position.copy(this.wv);q.scale.setScalar(x.hk==='hanky'?x.hks||1:1.2);q.rotation.y=S.t*.3}
  const ct=f.E.st==='sp'&&f.E.sp==='cut',tr=ct?x.tear||0:0;for(const k of[0,1]){q=need('sl'+k,ct&&f.S.t>.15?'slip':null);if(q){const h=a.h[k?'L':'R'],g=k?1:-1;this.wv.copy(h.P).addScaledVector(h.F,.125);q.position.set(g*(.0215+tr*.085),this.wv.y-.050,this.wv.z+.012);q.rotation.set(1.40,0,g*-.22*Math.min(1,tr*2));q.scale.set(.5,1,1)}}
  const ts=f.E.st==='sp'&&f.E.sp==='toast';for(const k of[0,1]){q=need('cup'+k,ts?'sake':null);if(q){const y=k?.055+f.S.his*.30:.055+f.S.my*.30;const o=this['cy'+k]=(this['cy'+k]===undefined?y:mix(this['cy'+k],y,.35));q.position.set(k?.062:-.062,o,.10);q.scale.setScalar(1.75)}}if(ts){this.m.cup=this.cy0}
  if(this.slip){this.slip.visible=!ct;this.slip.scale.x+=((f.fx?.half>0?.5:1)-this.slip.scale.x)*.2}}
 toilet(a,f,sp,dt){const on=sp&&f.E.sp==='toilet'&&sp.ph!=='leave'&&sp.ph!=='done';if(!on){if(this.tw){this.tw=0;if(this.dec){this.dec.show(false);this.dec.tp.set(-.34,-1.05,-.56);this.dec.pos.copy(this.dec.tp);this.dec.yaw=this.dec.tyaw=.42;this.dec.over=null;this.dec=null}a.over=null;a.duckk=0;a.pk=9;a.tp.set(0,a.st.y,-.34);a.tyaw=0;a.pos.set(.5,a.st.y,-.75);a.yaw=-.9;camTo()}return}this.tw=1;const vis=SP.toilet.vis(sp.x);a.over=WALK;a.tp.set(mix(-.82,.92,sp.x),-.30,-1.67);a.pos.copy(a.tp);a.pos.y+=Math.abs(Math.sin(S.t*8))*.014;a.yaw=a.tyaw=1.15;a.g.position.y=vis?0:-.0;a.duckk=(a.duckk||0)+((vis?0:1)-(a.duckk||0))*(1-Math.exp(-14*dt));a.pos.y-=a.duckk*.75;if(sp.dec&&this.pals.length){const p=this.dec=this.pals[0];p.show(true);p.over=WALK2;p.tp.set(mix(.95,-.95,Math.min(1,sp.x*1.15)),-.30,-1.95);p.pos.copy(p.tp);p.yaw=p.tyaw=-1.15;p.update(dt,{E:{st:'act',t:0,dur:1},As:[]});this.wear(p,p.sun)}camTo(v3(0,.42,.62),v3(0,.12,-1.4),52,3)}
 // 提示箭頭
 hints(f,sp){if(!f.d||f.over||f.pause||f.play)return;const L=this.learn,md=this.hintMode;for(const a of f.As){if(a.type==='D')continue;const need=md===2||(md===1&&((L[a.type]||0)<4||a.trick&&(L.tI||0)<3));if(a.fe){continue}const s=a.pal?null:a.side==='L'?'R':'L',sd=a.side==='L'?-1:1,go=a.ph==='go',p=go?clamp(a.t/a.go):clamp(a.t/a.wind),pf=go&&p>=1-f.K.pf*(a.type==='I'?1.45:1);
    if(pf&&!a.fl&&a.type!=='E'){a.fl=1;if(s){const z=this.scr(this.tip(s,.15));part('spark',z,[0,0],{s:.75,life:.16,grow:.5})}}
    if(!need)continue;if(a.type==='I'){if(!a.look)continue;if(a.trick&&!a.g2){if(!a._tw&&(L.trk||0)<4){a._tw=1;L.trk=(L.trk||0)+1;word('還沒，他在騙你',{x:S.w/2,y:S.h*.50},{s:27,c:'#fff',c2:'#dfe8ee',life:.6})}continue}const X=S.w/2+(a.look==='L'?-1:1)*118*FX.size;hint({k:a.look,x:X,y:S.h*.56,p:1,w:0,s:1.05});continue}
    const z=s?this.scr(this.tip(s,.10)):this.scr(v3(sd*.16,.2,0));if(a.type==='H'){hint({k:'hold',x:S.w/2,y:S.h*.70,s:1.15,a:a.ph==='wind'?.5+.5*p:1});continue}if(a.type==='W'){hint({k:'hold',x:S.w/2+sd*60*FX.size,y:S.h*.66,s:1.05,a:go?1:.25+.5*p});continue}
    const k=a.type==='S'?'U':a.type==='G'||a.type==='E'?'D':a.side,x=a.type==='S'||a.type==='E'?S.w/2+sd*34*FX.size:a.type==='G'?S.w/2+sd*92*FX.size:clamp(z.x+sd*38*FX.size,54*FX.size,S.w-54*FX.size),y=a.type==='S'||a.type==='G'||a.type==='E'?S.h*.70:clamp(z.y,S.h*.36,S.h*.62);hint({k,x,y,p,w:!go,s:pf?1.25:1.05})}
  const op=f.open();if(op&&op!=='wind'&&op!=='back'&&f.M.lock<=0&&(md===2||(md===1&&(L.U||0)<14))&&(op==='stun'||op==='act'))hint({k:'U',x:S.w/2,y:S.h*.765,p:1,s:op==='stun'?1.2:1.0,a:op==='stun'?1:.85});
  if(f.dishes>0&&!f.As.length&&(md===2||(L.dish||0)<3)){hint({k:'L',x:S.w/2-86*FX.size,y:S.h*.60,p:1,s:.9});hint({k:'R',x:S.w/2+86*FX.size,y:S.h*.60,p:1,s:.9})}
  if(f.E.sp==='toast'&&sp&&sp.ph==='low'&&md&&(md===2||(L.xtoast||0)<3)&&sp.my>sp.his-.02)hint({k:'D',x:S.w/2-70*FX.size,y:S.h*.62,p:1,s:1.15});
  if(f.E.st==='guard'&&md===2||(f.E.st==='guard'&&(L.gd||0)<3)){hint({k:'L',x:S.w/2-80*FX.size,y:S.h*.60,p:1,s:.8,a:.8})}
  if(f.E.sp==='calc'&&(md===2||(L.xcalc||0)<3))hint({k:sp.side,x:S.w/2+(sp.side==='L'?-1:1)*96*FX.size,y:S.h*.52,p:1,s:1.1});if(f.E.sp==='cry'&&!f.hold.on)hint({k:'hold',x:S.w/2,y:S.h*.68,s:1.2});if(f.E.sp==='selfie'&&(L.xselfie||0)<3&&!f.As.length&&sp.t>.45)hint({k:sp.side,x:S.w/2+(sp.side==='L'?-1:1)*96*FX.size,y:S.h*.50,p:.8,w:1,s:1});
  if(f.E.sp==='spin'&&(md===2||(L.xspin||0)<3)){const p=sp.t/sp.T,e=Math.abs(p-Math.round(p))*sp.T;if(Math.round(p)>=1&&e<.17*f.K.w)hint({k:'U',x:S.w/2,y:S.h*.74,p:1,s:1.15})}}
}
// 工讀生：左手拿點菜機，右手自然垂著。兩隻手分開，不會互相擠
const KH={L:[[.110,.010,.185],[-.50,.22,.84],[-.22,.90,-.38],'wrap',[1,-.75,0]],R:[[.222,-.185,-.035],[.03,-1,.16],[-1,-.03,.05],'relax',[.5,-.2,-.7]]};
import KM from './kidmove.json';
// 身體和頭用真人「站著等」的動作（CMU 動作捕捉），手跟著胸口走
const KQ=new Float32Array(9),_kv=v3(),_ke=new T.Euler();const kmove=t=>{const n=KM.q.length,x=t*KM.f%n,i=x|0,u=x-i;for(let k=0;k<9;k++){const g=d=>KM.q[(i+d+n)%n][k]/1000,a=g(-1),b=g(0),c=g(1),d=g(2);KQ[k]=b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))}return KQ};
const KID=(a)=>{const f=a.fs,q=kmove(a.t),c=Math.cos(a.yaw),n=Math.sin(a.yaw),R=(v,x,y,z,o)=>{_kv.set(x,o?y+.20:y,z).applyEuler(_ke.set(a.lean.x-.06,a.lean.y,a.lean.z));v.set(_kv.x*c+_kv.z*n+(o?a.pos.x:0),_kv.y-(o?.20:0),-_kv.x*n+_kv.z*c+(o?a.pos.z:0))};a.hk=16;for(const s of['L','R']){const h=a.h[s],g=h.sg,[P,F,N,ps,po]=KH[s],m=s==='R'?1:.35;R(h.tP,P[0]*g+q[6]*m,P[1]+q[7]*m*.6,P[2]+q[8]*m,1);R(h.tF,F[0]*g,F[1],F[2]);h.tF.normalize();R(h.tN,N[0]*g,N[1],N[2]);h.tN.normalize();h.pose=ps;R(h.tpo,po[0]*g,po[1],po[2]);h.k=16;h.lc=1}a.put('L','calc');a.tl.set(.06,0,0);if(a.wince>0){a.face('ouch');a.face({blinkL:.9,blinkR:.9});a.tl.set(-.08,0,0);a.th.set(.12,0,.05)}else if(a.serve>0){a.face('shy');a.th.set(.22,0,0);a.tk[1]=.3}else{a.face('calm');a.face({browSad:.55,frown:.2});a.tl.set(.06+q[0],q[1],q[2]);a.th.set(.08+q[3],q[4],q[5]);a.tk[0]=q[4]*.45;a.tk[1]=.10+q[3]*.3}};
const PALIDLE=(a)=>{a.lap('L');a.lap('R');a.face('laugh');a.tl.set(.1,0,Math.sin(a.t*6)*.05)};
const WALK=(a)=>{const s=Math.sin(S.t*8);for(const k of['L','R']){const h=a.h[k],g=k==='L'?1:-1;h.tP.set(a.pos.x+.02+.11*s*g,-.06+a.pos.y+.42,a.pos.z-g*(.27-.16*Math.min(1,(a.duckk||0)*3)));h.tF.set(.3+s*g*.4,-.8,.0).normalize();h.tN.set(0,0,g).normalize();h.pose='relax';h.tpo.set(-.6,-.3,-g*.6*(1-Math.min(1,(a.duckk||0)*3)))}a.put('R','purse');a.put('L',null);a.tl.set(.05,0,s*.05);a.th.set(0,.25,0);a.face('smug');a.tk[0]=.4};
const WALK2=(a)=>{const s=Math.sin(S.t*8+1);for(const k of['L','R']){const h=a.h[k],g=k==='L'?1:-1;h.tP.set(a.pos.x-.02-.09*s*g,-.06+a.pos.y+.42,a.pos.z+g*.25);h.tF.set(-.3+s*g*.4,-.8,0).normalize();h.tN.set(0,0,-g).normalize();h.pose='relax';h.tpo.set(.6,-.3,g*.6)}a.tl.set(.05,0,s*.05);a.th.set(0,-.25,0);a.face('happy')};

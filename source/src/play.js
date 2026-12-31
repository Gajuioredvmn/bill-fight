// 一攤的底子：九個人九種玩法，共用這裡的時間、輸入、比分、演出
import {T,S,C,PO,SURF,v3,clamp,mix,ease,prop,PR,camTo,camCut,shake,proj} from './stage.js'; import {ACT,HURT} from './actor.js'; import {SIG} from './sig.js'; import * as FXM from './fx.js'; import * as A from './audio.js'; import {Fight} from './fight.js'; import {$,root,spr,ico} from './ui.js';
const {word,burst,part,ring,hint,FX}=FXM;
export class Stop extends Error{}
// 回合中途被切斷：推到底了，或是加賽失手
export class Cut extends Error{}
const NO='一二三';
export const BLUE={c:'#e8f8ff',c2:'#8fd0ec',o:'#142c4c'},PINK={c:'#ffd0dc',c2:'#ff7f9f',o:'#7a1c3a'};
// 帳單愈靠近他，愈難推。後面的人力氣也愈大
export const tug=(bar,n,hd=1)=>n>0?n*clamp(1-(bar-62)/60,.45,1)*clamp(1.75-.75*hd,.6,1.2):n*hd;
const HD={ade:.80,qi:.86,yi:.92,jiu:.94,lin:1.0,hao:1.10,bo:1.14,ma:1.26,nv:1.40};
export class Play{
 constructor(G,d,o={}){this.play=1;this.emo=1;this.hab={L:0,R:0};this.pts=0;this.sgc=0;this.G0=SIG[d.id];this.G=G;this.V=G.V;this.hud=G.hud;this.d=d;this.o=o;const D=o.diff??1,h=o.help||0;this.D=D;this.ez=[1.28,1,.84][D]*(1+h*.08)*(o.slow||1);this.dm=[.68,1,1.2][D]*(1-h*.10)*(o.dmg||1);
  this.hd=HD[d.id]||1;this.lp=-1;this.inR=0;this.ot=0;this.won=0;this.rr=(o.rr||[]).slice(0,o.from||0);this.why='';this.nb=50;this.stp=[0,1];this.she=['qi','yi','lin','ma','nv'].includes(d.id);this.bar=o.bar??50;this.gi=o.gi||0;this.gm=6;this.sk=(o.load||[]).map(id=>({id,n:o.uses?.[id]??1}));this.fx={};this.lim=0;this.rt=0;this.shutMax=0;
  this.E={st:'act',act:'ready',t:0,dur:9};this.As=[];this.S=null;this.hold={on:false};this.M={k:'',t:9,lock:0};this.dishes=0;this.banners=[];this.stat={pf:0,good:0,hit:0,whiff:0,fool:0,pay:0,ult:0,best:0,combo:0,t:0};
  this.T=new Set();this.J=new Set();this.over=null;this.pause=null;this.time=0;this.inp=null;this.own=[];this.els=[];this.P=new Map();this.boost=null;this.sp=1;this.le={}}
 // ---- 時間 ----
 update(dt){if(this.over||this.pause)return;if(this.fx.slow>0){this.fx.slow-=dt;dt*=.62}if(this.fx.shield>0)this.fx.shield-=dt;dt*=this.sp;this.time+=dt;this.stat.t+=dt;this.E.t+=dt;
  for(const f of[...this.T])f(dt);if(this.bot&&!this.over)this.bot(dt);this.beat(dt)}
 // 輸了之後，劇本還想繼續演，就在這裡停住（以前會卡死）
 wait(t){if(this.over)return Promise.reject(new Stop());if(this.ck)return Promise.reject(new Cut(this.ck));const q=new Promise((r,j)=>{let k=0;const f=d=>{k+=d;if(k>=t){this.T.delete(f);this.J.delete(j);r()}};this.T.add(f);this.J.add(j)});q.catch(()=>{});return q}
 until(fn,mx=1e9){if(this.over)return Promise.reject(new Stop());if(this.ck)return Promise.reject(new Cut(this.ck));const q=new Promise((r,j)=>{let k=0;const f=d=>{k+=d;let v=fn(d,k);if(!v){if(k<mx)return;v=0}this.T.delete(f);this.J.delete(j);r(v)};this.T.add(f);this.J.add(j)});q.catch(()=>{});return q}
 get bot(){return this._b_}
 set bot(f){const o=this._b_;if(f&&o)for(const k of['r','v','e','s','h'])f[k]=o[k];if(!this._b0)this._b0=f;this._b_=f}
 tick(f){this.T.add(f);return()=>this.T.delete(f)}
 kill(r){if(this.over)return;this.over=r;for(const j of[...this.J])j(new Stop());this.J.clear();this.T.clear();this.inp=null;this.V.a&&(this.V.a.over=null);this.V.m&&(this.V.m.fn=null)}
 // ---- 比分 ----
 // 只有回合進行中才算分。0＝被推到底，當場輸；100＝推到他的底，這回合直接拿下
 mv(n){if(!this.inR&&!this.micro||this.ot)return;if(n<0)n*=this.dm*(this.fx.shield>0?.4:1);if(!this.micro)n=tug(this.bar,n,this.hd);this.bar=clamp(this.bar+n,0,100);if(Math.abs(n)>1.5)this.hud.bump(n);this.edge()}
 edge(){if(!this.inR||this.ot)return;if(this.bar<=0){this.why='bar';this.kill('lose')}else if(this.bar>=100)this.cut('ko');else if(this.bar<20){if(!this.dg){this.dg=1;this.word('快被推到底了！',{s:38,...BLUE,life:1.1},{x:S.w/2,y:S.h*.50});A.s('strain',{v:.8})}}else if(this.bar>30)this.dg=0}
 cut(k){if(this.over||this.ck)return;this.ck=k;const e=new Cut(k);for(const j of[...this.J])j(e);this.J.clear();this.T.clear();this.inp=null}
 gauge(n){const o=this.gi;this.gi=clamp(this.gi+n,0,this.gm);if(this.gi>=this.gm&&o<this.gm)A.s('gauge',{})}
 get mult(){return 1+Math.min(12,this.stat.combo)*.05}
 score(n){this.pts+=Math.round(n*100*this.mult);this.hud.combo(this.stat.combo,this.mult)}
 good(n,pf){this.stat[pf?'pf':'good']++;this.stat.combo++;this.stat.best=Math.max(this.stat.best,this.stat.combo);if(pf)this.gauge(1);this.score(n*(pf?1.6:1));this.mv(n*.72*this.mult);const a=this.V.a;if(a&&!a.noemo&&this.time-(this.et||-9)>.45){this.et=this.time;a.react('x',Math.min(3,this.stat.combo/3|0))}}
 bad(n){this.stat.hit++;this.stat.combo=0;this.gauge(-1);PO.uHurt.value=.55;shake(.55);this.hud.combo(0);this.mv(-n);if(this.over)return;const a=this.V.a;if(a&&!a.noemo)a.react('o');if(this.time-this.sgc>5.5&&!this.nosig){this.sgc=this.time;this.taunt()}else if(Math.random()<.6)this.V.my('ow',{cd:3})}
 // 得手了：口頭禪＋招牌手勢（不打斷玩法）
 taunt(){const G=this.G0,V=this.V;if(!G||!V.a)return;V.a.sgt=0;V.a.sgT=1.05;V.a.sgk=1;this.bt=0;this.his('sig',{force:1,nosub:1});this.cpw(.9,S.h*.27)}
 cpw(life,y){const G=this.G0,n=G.cp.length;word(G.cp,{x:S.w/2,y},{s:n>6?42:n>5?46:n>3?52:74,life,c:G.c,c2:G.c2,shake:1.5})}
 beat(d){const a=this.V.a,G=this.G0;if(!a||!G||!(a.sgT>0)||(a.sgk??1)<.7){this.bt=0;return}const o=this.bt||0;this.bt=o+d;const k=G.p*.35;if(Math.floor((this.bt-k)/G.p)>Math.floor((o-k)/G.p)&&this.bt<1.2){A.s(G.snd,{v:.7});shake(this.d.id==='bo'?.45:.2);if(G.cam){C.p.y-=.022;C.l.y-=.03}}}
 // 亮招牌：特寫，喊口頭禪，做手勢
 async sig(o={}){this.clean();const V=this.V,G=this.G0;if(!G)return;this.pose('ready');this.d.id==='ma'?camTo(v3(0,.335,.60),v3(0,.265,-.26),54,8):camTo(v3(0,.45,.74),v3(0,.28,-.26),50,8);await this.wait(.18);V.a.sgt=0;V.a.sgT=9;V.a.sgk=1;this.bt=0;const q=this.his('sig',{force:1,nosub:1});V.a.emote(G.e,Math.max(1.1,q));this.cpw(Math.max(1.2,q),S.h*.70);await this.wait(Math.max(1.35,q+.15));V.a.sgT=0;V.a.put('L',null);V.a.put('R',null);this.sgc=this.time;camTo()}
 // 獨門絕招：名字砸在畫面上，然後才教你怎麼破
 async ultc(how,g){this.clean();const V=this.V,G=this.G0,A_=V.a;this.pose('ready');A.duck?.(.5);PO.uSp.value=1;PO.uDk.value=.35;A.s('ultfoe',{});A_.emote('glare',1.0);const y=this.d.id==='ma'?-.10:0;let go_=0;const eL=A_.r.B['eye.L'],eR=A_.r.B['eye.R'],ey=v3(),e2=v3();let eh=0;const fol=this.tick(()=>{eL.getWorldPosition(ey);eR.getWorldPosition(e2);const h0=clamp((ey.y+e2.y)/2,.2,.52);eh=eh?mix(eh,h0,.12):h0;const h=eh-.03;go_?(y?camTo(v3(.05,h+.02,.50),v3(-.01,h-.05,-.28),52,12,-.06):camTo(v3(.09,h+.03,.44),v3(-.01,h-.05,-.28),42,12,-.08)):camTo(v3(-.10,h+.02,.50),v3(.02,h-.05,-.28),y?46:40,9,.09)});const n0=V.say('nar','ulx',{ch:'foe',pr:9,force:1});const e=this.el(`<div class="ultn" style="--c1:${G.c};--c2:${G.c2}"><small class="rg">獨門絕招</small><b class="rg">${[...G.ult].map((c,i)=>`<i style="--d:${i*.09}s">${c}</i>`).join('')}</b></div>`);const nm=e.querySelector('b');nm.style.visibility='hidden';await this.wait(Math.max(.7,Math.min(1.5,n0)));nm.style.visibility='';e.classList.add('go');A.s('slam',{});A.s('boom',{v:.6});shake(.8);PO.uFl.value=.7;PO.uSp.value=1;go_=1;A_.sgt=0;A_.sgT=9;A_.sgk=1;this.bt=0;A_.emote(this.d.id==='bo'?'glare':this.d.id==='lin'?'smirk':'cackle',2);const q=this.his('ulx',{force:1,nosub:1});await this.wait(Math.max(1.35,q+.2));A_.sgT=0;A_.put('L',null);A_.put('R',null);e.classList.add('out');A.duck?.(1);PO.uDk.value=0;fol();camTo();await this.wait(.16);e.remove();this.ux=this.stat.hit+this.stat.fool;for(const k of['L','R','I'])if(V.learn[k]>2)V.learn[k]=2;if(how)await this.card('怎麼破？',how,g)}
 async ulte(){this.clean();this.pose('ready');camTo();if(this.stat.hit+this.stat.fool===this.ux){this.stat.ctr=1;A.s('duelwin',{});A.s('cheer',{});shake(.9);PO.uFl.value=1;PO.uSp.value=1;this.nosig=1;this.good(9,true);this.nosig=0;this.V.a.emote('awe',1.4);this.stun();this.V.a.hs='R';word('破！',{x:S.w/2,y:S.h*.34},{s:120,life:1.2,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',shake:3});this.his('hit',{force:1});await this.wait(1.35)}else{this.V.a.react('o');word('這招沒破',{x:S.w/2,y:S.h*.34},{s:34,life:1,...BLUE});await this.wait(.8)}this.pose('ready')}
 // 皮夾滿了、帶的招：每一種玩法都能用
 ult(){if(this.gi<this.gm||this.over||this.busy||!this.inp||!this.inR||this.ot)return;this.gi=0;this.stat.ult++;const V=this.V;V.f=this;V.on_ult({},this);V.a.over=null;const o=this.E;V.hs=.85;const rd=this.rd;setTimeout(()=>{if(!this.over&&this.inR&&this.rd===rd){camTo(this.cam?.[0],this.cam?.[1],this.cam?.[2],5);this.mv(12);this.boost&&this.boost(1)}},900)}
 skill(i){const s=this.sk[i];if(!s||s.n<=0||this.over||this.busy||!this.inp||!this.inR||this.ot)return;s.n--;const V=this.V;V.f=this;if(this.d.id==='nv'&&!this.seenSk){this.seenSk=1;V.on_nullskill();return}V.on_skill({id:s.id},this);V.gone=0;
  if(s.id==='bo')this.fx.slow=6;else if(s.id==='yi')this.fx.shield=9;else if(s.id==='lin'){this.mv(this.bar<50?50-this.bar:5)}else if(s.id==='ma'){this.fx.slow=4.5;this.fx.shield=6}else if(s.id==='qi'||s.id==='jiu')this.mv(9);else{this.mv(4);this.boost&&this.boost(.6)}}
 // ---- 道具和畫面元件（段落結束會收乾淨）----
 prop(n,p,r){const q=prop(n);if(p)q.position.set(...p);if(r)q.rotation.set(...r);this.V.g.add(q);this.own.push(q);return q}
 mesh(m){this.V.g.add(m);this.own.push(m);return m}
 drop(q){this.V.g.remove(q);const i=this.own.indexOf(q);if(i>=0)this.own.splice(i,1)}
 el(h){const e=$(h);root.append(e);this.els.push(e);return e}
 clean(){if(this._b0)this._b_=this._b0;for(const q of this.own)this.V.g.remove(q);this.own=[];SURF.items=null;this.lim=0;const cd=this.hud.q('#cand');if(cd)cd.style.display='none';for(const e of this.els)e.remove();this.els=[];this.inp=null;this.boost=null;this.sp=1;const V=this.V;if(V.a){V.a.over=null;V.a.amp=0;V.a.side=0}if(V.m){V.m.fn=null;V.m.fwT=0}this.goal(null);if(V.tray)V.tray.visible=true}
 goal(h){if(h===null){this.gE?.remove();this.gE=null;return}if(!this.gE){this.gE=$('<div id="goal"></div>');this.hud.el.append(this.gE)}if(this.gE._h!==h){this.gE._h=h;this.gE.innerHTML=h}}
 pose(n,x={}){this.V.a.over=null;this.E={st:'act',act:n,t:0,dur:x.dur||9,...x};return this}
 stun(x={}){this.V.a.over=null;this.E={st:'stun',t:0,dur:9,...x}}
 act(f){this.V.a.over=f}
 his(k,o={}){return this.V.his(k,{pr:3,...o})}
 kid(k,o={}){return this.V.say('kid',k,{ch:'kid',pr:4,...o})}
 word(t,o={},p){const x=p||{x:S.w/2,y:S.h*.36};word(t,x,{s:50,life:1,...o})}
 // ---- 提示：沒學會之前一定看得到，學會了就收起來，失手了再拿出來 ----
 need(k,n=2){const md=this.V.hintMode;if(md===2)return true;if(!md)return false;return(this.le[k]?.g||0)<(this.micro||this.d.id==='nv'?1:n)}
 // 這一招第一次遇到：時間會慢下來等你
 fst(k){return this.V.hintMode>0&&!this.micro&&this.d.id!=='nv'&&!(this.le[k]?.ok)}
 got(k){const q=this.le[k]??={g:0,ok:0};q.g++;q.ok=1;const e=this.tlE;if(e){e.classList.add('out');setTimeout(()=>e.remove(),220);this.tlE=null}}
 slip(k){const q=this.le[k]??={g:0,ok:0};q.g=0}
 // 一句話講清楚：為什麼沒中、現在該做什麼（同一句不會一直疊）
 tell(t,o={}){if(this.tlE&&this.tlT===t&&this.time-this.tl0<.5)return;const hh=this.tlH??={};if(o.c==='go'&&this.sp>=1&&hh[t]!==undefined&&this.time-hh[t]<6)return;hh[t]=this.time;this.tlT=t;this.tl0=this.time;this.tlE?.remove();const e=this.tlE=this.el(`<div class="tell ${o.c||''}">${t}</div>`);const T_=o.t||1.5;let k=0;setTimeout(()=>{if(e.isConnected){e.remove();if(this.tlE===e)this.tlE=null}},(T_+1)*1000);const f=this.tick(d=>{k+=d/(this.sp||1);if(k>T_||!e.isConnected){f();e.classList.add('out');setTimeout(()=>e.remove(),220);if(this.tlE===e)this.tlE=null}})}
 // 目標框：東西會落在哪裡（框）、什麼時候動手（外框縮到跟裡面一樣大）
 frame(c=''){const e=this.el(`<div class="mk ${c}"><i></i><u></u><b></b></div>`),b=e.lastChild,u=e.children[1];e.style.opacity=0;let on_=-1,tx='';return{el:e,set(z,k,on,t=''){e.style.opacity=1;e.style.transform=`translate(${z.x.toFixed(1)}px,${z.y.toFixed(1)}px)`;u.style.transform=`scale(${(1+Math.max(0,1-k)*1.5).toFixed(3)})`;if(on!==on_){on_=on;e.classList.toggle('on',!!on)}if(t!==tx){tx=t;b.textContent=t}},hide(){e.style.opacity=0}}}
 scr(p,dy=0){return this.V.scr(p,dy)}
 // 一回合：從中間開始 → 做完這一回合的每一段 → 看帳單在誰那邊。沒過半就加賽，一次定輸贏
 async round(i,fs,o={}){if(!this.at(i))return;const V=this.V,H=this.hud;this.rd=this.lp=i;this.bar=clamp(this.nb,8,92);this.nb=50;this.dg=0;this.gd=0;this.stp=[0,fs.length];H.lamps(i);this.busy=0;
  const cs=this.o.cs||{};if(!cs.rule3){await this.card('連拿三回合','每回合，帳單從中間開始。<br><b>回合結束，紅色過半，就是你的。</b><br>沒過半，加賽一次，做錯就輸。<br>中途被推到底，也算輸。');cs.rule3=1}
  this.word('第'+NO[i]+'回合',{s:54,bg:'strokeK',c:'#fff6dc',c2:'#ffd23a',life:1.1},{x:S.w/2,y:S.h*.36});A.s('gong',{});await this.wait(1.0);
  this.inR=1;let r='win';try{for(const [k,f] of fs.entries()){this.stp=[k,fs.length];await f()}}catch(e){if(!(e instanceof Cut))throw e;r='ko'}
  this.inR=0;o.off?.();this.reset();r=await this.settle(i,r);this.rr[i]=r;if(o.talk)this.nb=50+Math.round((await this.talk(o.talk))*.6)}
 // 半路切斷的時候，把人和東西都收回原位
 reset(){this.ck='';this.clean();const V=this.V,a=V.a;this.fx.drunk=0;this.fx.shut=0;C.troll=0;a.pk=6;if(V.dec){const q=V.dec;q.show?.(false);q.over=null;q.tp.set(-.34,-1.05,-.56);q.pos.copy(q.tp);V.dec=null}PO.uDk.value=0;A.duck?.(1);if(V.m)V.m.strain=0;a.snapN=0;a.sgT=0;a.put('L',null);a.put('R',null);if(a.st)a.tp.set(0,a.st.y,-.34);a.tyaw=0;if(V.tray)V.tray.position.z=.10;this.cam=null;this.pose('ready');camTo()}
 async settle(i,r){(this.log||=[]).push([i,r==='ko'?'KO':Math.round(this.bar),Math.round(this.time)]);const H=this.hud,V=this.V,n=NO[i],he=this.she?'她':'他',Y={x:S.w/2,y:S.h*.34};this.busy=1;this.nosig=1;
  if(r==='ko'){this.bar=100;A.s('boom',{});shake(1);PO.uFl.value=.8;this.stat.ko=(this.stat.ko||0)+1;if(i===2)this.stat.ctr=1;this.word('推到底！',{s:74,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',life:1.3,shake:2},Y);await this.wait(1.1)}
  else{A.s('gong',{});H.verdict(this.bar);await this.wait(.9);if(this.bar<=50){r='ot';await this.extra(he)}}
  H.lamps(i+1);H.verdict(null);this.gd=1;A.s('roundwin',{});shake(.5);V.a.react('x',3);this.word(r==='ot'?'加賽，贏了！':i===2?'三回合全拿！':`第${n}回合，你的！`,{s:i===2||r==='ot'?52:46,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',life:1.3},Y);V.blowPile?.('R',1.2);await this.wait(1.3);
  this.nosig=0;if(i===2){this.won=1;this.bar=100}this.busy=0;return r}
 // 加賽：這個人的一小關，失手一次就輸
 async extra(he){const L=this.mic,q=L[Math.random()*L.length|0],bt=this.batt,ez=this.ez,h0=()=>this.stat.hit+this.stat.fool,st={hit:this.stat.hit,fool:this.stat.fool};this.V.a.emote?.('smirk',1);this.word(this.bar>49.5?'剛好一半！':he+'那邊比較多',{s:42,...BLUE,life:1.1},{x:S.w/2,y:S.h*.34});await this.wait(1.1);this.hud.verdict(null);
  this.ot=1;this.micro=1;this.bar=50;let ok=1;await this.card('加賽！',`${q.h}<br><b>一次定輸贏，做錯就輸。</b>`,q.g,this.bot?1.5:7);const h=h0();let t=0;const off=this.tick(d=>{if(t>0||h0()>h){t+=d;if(t>1.1)this.cut('ot')}});
  try{const v=await q.f(this,this.lp*2);if(v===false||v==='lose')ok=0}catch(e){if(!(e instanceof Cut))throw e;ok=0}off();if(h0()>h)ok=0;this.reset();this.batt=bt;this.ez=ez;this.busy=1;
  if(!ok){this.why='ot';this.bar=0;this.word('加賽，失手了',{s:48,...BLUE,life:1.3},{x:S.w/2,y:S.h*.34});A.s('fail',{});await this.wait(1.1);this.kill('lose');throw new Stop()}
  this.ot=0;this.micro=0}
 at(n){return(this.o.from||0)<=n}
 // 開場大字卡：一個動詞＋一句怎麼做，手指示範
 async card(verb,how,g,T_){const cs=this.o.cs||{},ky=this.d.id+how.length+verb,nw=!T_&&!cs[ky];if(!T_)T_=nw?(this.bot?2.2:9):1.7;cs[ky]=1;const b=$(`<div class="card"><div class="vb rg">${verb}</div><div class="hw">${how}</div>${g?`<div class="gs ${g}">${spr('palm',17)}</div>`:''}${nw?'<div class="tp">點一下，開始</div>':''}</div>`);root.append(b);this.els.push(b);A.s('gong',{v:.7});const t0=performance.now();let tap=0;const p=()=>{if(performance.now()-t0>500)tap=1};root.addEventListener('pointerdown',p);try{await this.until((d,k)=>k>T_||!!tap)}finally{root.removeEventListener('pointerdown',p);b.classList.add('out');setTimeout(()=>b.remove(),200)}}
 // ---- 輸入 ----
 get TH(){return Math.max(18,Math.min(innerWidth,innerHeight)*.055)}
 // 說明卡關掉的時候手指還按著，就當成已經按下去
 get inp(){return this._in}
 set inp(v){this._in=v;if(v&&v.down&&this.P&&this.P.size){const p=[...this.P.values()].pop();v.down(p.x,p.y,p.id)}}
 pd(e){const p={x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,sx:e.clientX,sy:e.clientY,t:performance.now(),n:0,id:e.pointerId};this.P.set(e.pointerId,p);this.inp?.down?.(p.x,p.y,e.pointerId)}
 pm(e){const p=this.P.get(e.pointerId);if(!p)return;const I=this.inp,dx=e.clientX-p.x,dy=e.clientY-p.y,now=performance.now();p.x=e.clientX;p.y=e.clientY;if(!I)return;const dt=Math.max(1,now-(p.lt||now-16));p.lt=now;p.vx=mix(p.vx||0,dx/dt,.5);p.vy=mix(p.vy||0,dy/dt,.5);I.move?.(dx,dy,p.x,p.y,e.pointerId,p);
  if(I.swipe){const X=p.x-p.x0,Y=p.y-p.y0,D=Math.hypot(X,Y);if(D>this.TH*(p.n?1.5:1)&&(!p.n||now-p.ft>110)){const k=Math.abs(X)>Math.abs(Y)?(X<0?'L':'R'):(Y<0?'U':'D');if(!p.n||k!==p.lk||now-p.ft>150){p.n++;p.lk=k;p.ft=now;I.swipe(k,Math.hypot(p.vx,p.vy))}p.x0=p.x;p.y0=p.y}}}
 pu(e){const p=this.P.get(e.pointerId);if(!p)return;this.P.delete(e.pointerId);const I=this.inp;if(!I)return;I.up?.(p.x,p.y,e.pointerId,p);if(Math.hypot(p.x-p.sx,p.y-p.sy)<this.TH*.7&&performance.now()-p.t<350)I.tap?.(p.x,p.y)}
 key(k,dn){const I=this.inp;if(!I)return;if(k===' '){dn?I.down?.(S.w/2,S.h*.6,'k'):I.up?.(S.w/2,S.h*.6,'k',{vx:0,vy:0});return}if(dn){I.key?I.key(k):I.swipe?.(k,1.2)}}
 // 螢幕座標 → 桌面座標
 table(x,y,h=0){const r=new T.Raycaster();r.setFromCamera(new T.Vector2(x/S.w*2-1,1-y/S.h*2),S.cam);const o=r.ray.origin,d=r.ray.direction,t=(h-o.y)/d.y;return v3(o.x+d.x*t,h,o.z+d.z*t)}
 wpp(z=.05){const c=S.cam,d=c.position.distanceTo(v3(0,.12,z));return 2*Math.tan(c.fov*Math.PI/360)*d/S.h}
 // ---- 左右拍（阿德、伯父、老闆娘會用到，沿用原本的對打規則，但照劇本走）----
 slaps(script,x={}){if(this.over)return Promise.reject(new Stop());if(this.ck)return Promise.reject(new Cut(this.ck));return new Promise((res,rej)=>{const G=this.G,V=this.V;V.a.over=null;const pf0=this.stat.pf,gd0=this.stat.good,f=new Fight(this.d,{hab:this.hab,diff:this.D,help:this.o.help||0,single:1,noOpen:1,script:script.slice(),mod:{w:x.w||1,s:x.s||1},bar:this.bar});if(this.ot)f.tug=()=>0;else if(!this.micro)f.tug=(b,n)=>tug(b,n,this.hd);if(x.R)f.sR=x.R;f.gi=this.gi;f.gm=this.gm;f.sk=this.sk;f.stat=this.stat;f.fx=this.fx;f.shutMax=this.shutMax;this.sub=f;V.bind(f);V.end=null;const done=v=>{if(this.sub!==f)return;this.sub=null;this.bar=clamp(f.bar,0,100);this.gi=f.gi;f.over=f.over||'end';if(G.f===f)G.f=this;V.f=null;V.m.mode='rest';V.m.stop();V.a.over=null;V.a.tp.set(0,V.a.st.y,-.34);V.a.tyaw=0;this.pose('ready');this.pts+=((f.stat.pf-pf0)*320+(f.stat.good-gd0)*160)*(1+Math.min(12,f.stat.combo)*.05)|0;this.hud.combo(f.stat.combo,this.mult);if(v==='lose'){this.why='bar';rej(new Stop());this.kill('lose')}else if(this.inR&&!this.ot&&this.bar>=99.5){this.cut('ko');rej(new Cut('ko'))}else res(v)};this.subEnd=done;
  V.ui={bar(){},sub(){},cmd(){},ev:(k,q)=>{if(k==='bar'&&Math.abs(q.n)>1.5)this.hud.bump(q.n);if(k==='win'||k==='scripted')done('ok');if(k==='lose')done('lose')}};if(x.setup)x.setup(f,V);G.f=f})}
 // ---- 最後一下：每一攤都用同一招收尾 ----
 async finish(o={}){this.clean();const V=this.V,G=this.G;this.busy=1;V.a.noemo=1;V.a.em=null;V.a.put('L',null);V.a.put('R',null);
  // 口頭禪講到一半，講不下去了
  {const g=this.G0,ma=this.d.id==='ma';let t=0;if(o.act)this.act(A_=>{o.act(A_);if(!ma&&t<1.0)g.g(A_,t*.55,.5*(1-clamp((t-.45)/.5)));if(t>.9){A_.put('L',null);A_.put('R',null)}});const off=this.tick(d=>{t+=d});camTo(v3(0,.44-(ma?.06:0),.64),v3(0,.31-(ma?.09:0),-.26),44,5);const q=this.his('sigx',{force:1});await this.wait(Math.max(1.6,q+.35));off();if(o.act)this.act(o.act)}
  camTo(v3(0,.42,.80),v3(0,.24,-.28),o.f||50,3);await this.wait(o.pre??.35);let go=0;this.inp={swipe:k=>{if(k==='U')go=1}};this.word(o.t||'換你了',{s:34,bg:'strokeK',c:'#fff6dc',c2:'#ffd23a',life:1.6},{x:S.w/2,y:S.h*.20});await this.until((d,k)=>{hint({k:'U',x:S.w/2,y:S.h*.62,p:1,s:1.35});if(this.bot&&k>.3)go=1;return go||k>25});this.inp=null;V.my('ult',{pr:9,force:1,sub:1});A.s('ultme',{});PO.uSp.value=1;camTo(v3(0,.40,.98),v3(0,.26,-.3),68,9,-.05);
  await new Promise(r=>{let dn=0;const go_=()=>{if(dn)return;dn=1;const p=V.trayP(),z=V.scr(p);PO.uFl.value=1;shake(1);C.punch=1;PO.uPu.value=.6;burst(z,{s:1.5,spark:16,life:.4});A.s('slam',{});A.s('boom',{});V.blowPile('R',1.6);V.scatter('B',46,p,[0,2.2,-.2],1.5);for(let i=0;i<8;i++)V.addBill('B');ring(z,{s:2.6,life:.5});V.a.jolt={t:0,a:1,d:1};this.bar=100;this.hud.bump(9);if(V.k)V.k.wince=1;r()};V.m.ult(go_);this.wait(1.1).then(go_,()=>{})});await this.wait(.35);this.busy=0;this.kill('win')}
}

// 續攤：一攤接一攤，臉皮三張，丟光就回家
import {G,sv,save,wait,waitTap,stage,loadStage} from './main.js'; import {FOES} from './foes.js'; import {MICRO} from './acts.js'; import {BLUE} from './play.js'; import {S,v3,camTo,camCut,shake,PO} from './stage.js'; import * as A from './audio.js'; import * as FXM from './fx.js'; import {screen,on,ico,spr,money,fade,root,$} from './ui.js';
const DISH=[
 {k:'rice',n:'白飯加大',ic:'chop',d:'補一張臉皮',f:b=>b.face=Math.min(5,b.face+1),need:b=>b.face<4},
 {k:'clam',n:'炒海瓜子',ic:'wok',d:'大家的動作，慢一點',f:b=>b.slow*=1.08},
 {k:'chick',n:'麻油雞腿',ic:'leg',d:'下一次失手，雞腿幫你擋',f:b=>b.guard++},
 {k:'lu',n:'滷肉飯',ic:'env',d:'下一攤，直接請掉',f:b=>b.skip++},
 {k:'gao',n:'高粱一杯',ic:'sake',d:'接下來三攤，慢很多',f:b=>b.zz=3},
 {k:'beer',n:'冰啤酒',ic:'mug',d:'每一攤的帳單，貴一倍。錢才花得完',f:b=>b.pr*=2,once:1},
 {k:'tofu',n:'麻辣臭豆腐',ic:'heart',d:'每請五攤，補一張臉皮',f:b=>b.reg=1,once:1}];
export async function endless(back){
 const b={slow:1,face:3,guard:0,skip:0,zz:0,pr:1,reg:0,got:[]},met={};let n=0,total=0,last=-1,lk='',bag=[];
 G.mode='menu';G.hud.hide();A.music('title');
 const s=G.menuEl=screen('ew',`<div class="paper pl"><h2>續攤</h2><p>九個人輪流來，一關只有幾秒。<br>錯一次，丟一張臉皮。越來越快。</p><p style="text-align:center">最高紀錄：<b class="rg" style="color:#a5161a;font-size:1.4em">${sv.eb||0}</b> 攤</p><button class="plank a">走，續攤</button><button class="plank s w c">下次吧</button></div>`,'dim');s.style.background='#4a0e14 url(a/u_wall.webp) center/cover';
 const k=await new Promise(r=>{on(s.querySelector('.a'),()=>r(1));on(s.querySelector('.c'),()=>r(0))});if(!k){await fade(async()=>{s.remove();G.menuEl=null;back()});return}await fade(async()=>{s.remove();G.menuEl=null});A.s('ticket',{});
 const faces=()=>{const e=$(`<div class="faces">${Array.from({length:Math.max(0,b.face)},()=>ico('h_small',9)).join('')}${b.guard?ico('i_leg',8):''}</div>`);root.append(e);return e};
 for(;;){if(!bag.length){bag=[0,1,2,3,4,5,6,7,8].sort(()=>Math.random()-.5);if(bag[0]===last)bag.push(bag.shift());if(n<2){bag.sort((a,b)=>(a>3)-(b>3))}}const i=bag.shift();last=i;const d=FOES[i],L_=MICRO[d.id];let q;do q=L_[Math.random()*L_.length|0];while(L_.length>1&&q.k===lk);lk=q.k;const price=Math.round((800+Math.random()*2600+n*420)*b.pr/10)*10;
  await loadStage(d,{pals:d.id==='yi'});camCut();A.music('m'+d.mus);G.hud.el.classList.add('mini');G.hud.show();const sp=Math.pow(.965,n);const face=faces();const say=()=>FXM.word('第 '+(n+1)+' 攤',{x:S.w/2,y:S.h*.24},{s:44,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',life:1.0});
  if(b.skip>0){b.skip--;say();FXM.word('滷肉飯請了',{x:S.w/2,y:S.h*.42},{s:46,life:1.3});await wait(1.4);n++;total+=price;face.remove();await fade(async()=>{});continue}
  const slow=b.slow*(b.zz>0?1.25:1);if(b.zz>0)b.zz--;let guarded=0;
  const {r,f}=await stage(d,{n:0,name:`第${n+1}攤`,po:{slow:sp*slow},run:async p=>{p.micro=1;p.bar=50;p.noUlt=1;say();if(!met[q.k]){met[q.k]=1;await p.card(q.v,q.h,q.g,1.9)}else{p.word(q.v,{s:70,life:.8},{x:S.w/2,y:S.h*.42});A.s('gong',{v:.6});await p.wait(.75)}
   const h0=()=>p.stat.hit+p.stat.fool;let h=h0(),t=0;const chk=()=>{if(h0()>h){if(b.guard>0){b.guard--;guarded=1;h=h0();p.word('雞腿擋掉了',{s:36,life:1});return 0}return 1}return 0};const off=p.tick(dd=>{if(t>0||chk()){t+=dd;if(t>1.2)p.kill('lose')}});const v=await q.f(p,n);off();if(t>0||chk()||((v===false||v==='lose')&&!guarded)){await p.wait(.5);p.kill('lose')}else p.kill('win')}});face.remove();
  G.live=0;if(r==='quit'||r==='retry')break;
  if(r==='win'){n++;total+=price;if(b.reg&&n%5===0&&b.face<5){b.face++;FXM.word('補一張臉皮',{x:S.w/2,y:S.h*.56},{s:34,c:'#ffd0dc',c2:'#ff7f9f',o:'#7a1c3a',life:1.1})}A.s('slam',{});A.s('coins',{});shake(.6);G.V.scatter('B',18,G.V.trayP(),[0,2.0,-.2],1.2);G.stub={E:{st:'stun',t:0,dur:9},As:[],bar:100};FXM.word('請到了！',{x:S.w/2,y:S.h*.34},{s:56,bg:'strokeR',c:'#fff6dc',c2:'#ffd23a',life:1.0});if(Math.random()<.5)G.V.my('win',{pr:9,force:1,sub:1});await wait(.85);
   if(n%2===0){const L=DISH.filter(x=>!(x.once&&b.got.includes(x.k))&&(!x.need||x.need(b))).sort(()=>Math.random()-.5).slice(0,3);G.hud.hide();
   const e=screen('mn',`<div class="paper"><h2 style="margin-top:calc(1*var(--u))">加點一道</h2><p style="font-size:calc(3.9*var(--u));margin-top:calc(-1.6*var(--u))">已經請了 ${n} 攤，${money(total)} 元　臉皮 ${b.face} 張</p>${L.map((x,i)=>`<button class="opt" data-i="${i}"><span class="ck"></span>${ico('i_'+x.ic,15)}<span><b>${x.n}</b>${x.d}</span></button>`).join('')}</div>`,'dim');A.s('print',{v:.6});await new Promise(q=>e.querySelectorAll('.opt').forEach(o=>on(o,()=>{const x=L[+o.dataset.i];x.f(b);b.got.push(x.k);o.classList.add('on');A.s('stamp',{});setTimeout(()=>{e.remove();q()},380)})))}}
  else{b.face--;A.s('lose',{});shake(.7);G.stub={E:{st:'act',act:'laugh',t:0,dur:9},As:[],bar:10};FXM.word(b.face>0?'丟了一張臉皮':'臉丟光了',{x:S.w/2,y:S.h*.34},{s:44,...BLUE,bg:'strokeK',life:1.4});G.V.his('win',{pr:9,force:1});await wait(1.5);if(b.face<=0)break}
  await fade(async()=>{})}
 G.hud.el.classList.remove('mini');const nb=n>(sv.eb||0);if(nb){sv.eb=n;save()}A.music(null);G.hud.hide();const e=screen('ee',`<div class="rcpt"><h2>續攤結帳</h2><hr><div class="r"><span>連請</span><span>${n} 攤</span></div><div class="r"><span>總共</span><span>${money(total)} 元</span></div><div class="r"><span>加點</span><span>${b.got.length} 道</span></div><hr><div class="r t"><span>最高紀錄</span><span>${sv.eb||0} 攤</span></div>${nb&&n?`<div class="rank" style="bottom:auto;top:calc(3*var(--u));font-size:calc(9*var(--u));left:50%">新紀錄</div>`:''}</div><div class="foot"><button class="plank a">再續一攤</button><button class="plank s w c">回去睡覺</button></div>`,'dim');e.style.paddingTop='calc(var(--sat) + 10*var(--u))';A.s('print',{});
 on(e.querySelector('.a'),()=>fade(async()=>{e.remove();endless(back)}));on(e.querySelector('.c'),()=>fade(async()=>{e.remove();back()}))}

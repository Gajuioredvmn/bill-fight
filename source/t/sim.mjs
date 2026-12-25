// 模擬玩家：反應時間、失誤率不同的四種人
import {Fight,SP,rng} from '../src/fight.js'; import {FOES} from '../src/foes.js';
export const BOTS={noob:{rt:.33,sd:.09,miss:.22,pf:.30,read:.55,pays:.6,sp:.45},norm:{rt:.25,sd:.06,miss:.10,pf:.62,read:.80,pays:.85,sp:.72},pro:{rt:.19,sd:.03,miss:.03,pf:.90,read:.96,pays:1,sp:.94},mash:{mash:1}};
export function run(i,diff,bot,seed,o={}){const b=BOTS[bot],r=rng(seed+77),g=()=>{let s=0;for(let k=0;k<6;k++)s+=r();return(s-3)/Math.SQRT1_2*.5};let f;const plan=[];const at=(t,fn)=>plan.push([f.time+Math.max(0,t),fn]);let last={},duel=0;
 f=new Fight(FOES[i],{diff,seed,...o,on:(k,d,F)=>{f=F;if(b.mash)return;
  if(k==='wind'){const a=d;if(r()<b.miss)return;if(a.fe&&r()<b.read)return;const key={L:'L',R:'R',S:'U',G:'D',E:'D'}[a.type];const tgt=a.wind+a.go*(r()<b.pf?1-F.K.pf*.5:1-F.K.pf-.25);let t=Math.max(b.rt*(a.wind<.3?1:.6),tgt)+g()*b.sd;
    if(a.type==='I'){return}if(a.type==='H')return at(a.wind+a.go*.6+g()*b.sd,()=>F.holdOn()),at(a.wind+a.go+1.0,()=>F.holdOff());if(a.type==='W')return at(t,()=>{F.holdOff();F.holdOn()}),at(t+.4,()=>F.holdOff());if(a.type==='D')return;at(t,()=>F.act(key))}
  if(k==='glance'){const a=d.a;if(a.trick&&!a.g2&&r()<b.read)return;if(r()<b.miss)return;const s=d.side;const ff=a.wind-a.t+a.go*(r()<b.pf?1-F.K.pf*.8:.1);at(Math.max(b.rt,ff-(b.rt<.2?0:.02))+g()*b.sd,()=>F.act(s))}
  if(k==='special'){const n=d.n;const ok=r()<b.sp;if(n==='toilet'){at((ok?1.0+r()*1.2+.5:9)+b.rt,function T(){if(F.S?.n!=='toilet')return;if(SP.toilet.vis(F.S.x))F.tap('yi');else at(.25,T)})}if(n==='calc')at(.45+b.rt+(ok?.5:1.4)+g()*.1,()=>F.S?.side&&F.act(F.S.side));if(n==='cry')at(ok?.7:2.4,()=>F.holdOn()),at(4.2,()=>F.holdOff());if(n==='spin')for(let q=1;q<6;q++)if(r()<b.sp)at(q*.98*Math.sqrt(F.K.w)+g()*b.sd*1.3,()=>F.act('U'));if(n==='toast')for(let q=0;q<60;q++)at(q*.08,()=>F.S?.n==='toast'&&F.drag(ok?Math.max(.06,F.S.his-.08):F.S.his+(q>30?.05:-.05)))}
  if(k==='candy'&&r()<b.sp)at(b.rt+.1,()=>F.act('D'));if(k==='gauge')at(.6+r(),()=>F.ult());}});
 let n=0,mt=0;while(!f.over&&f.time<400&&n++<60000){f.update(1/60);if(f.pause==='round'){f.nextRound(duel++%2?6:0)}
  if(b.mash){mt-=1/60;if(mt<=0){mt=.13;f.act('LRU'[r()*3|0]);if(f.gi>=f.gm)f.ult();if(r()<.12)f.tap(r()<.3?'yi':'decoy')}}
  else{for(let j=plan.length-1;j>=0;j--)if(plan[j][0]<=f.time){const p=plan.splice(j,1)[0];p[1]()}
   const c=f.open();if(c&&f.M.lock<=0&&!f.As.some(a=>a.ph==='go'||(a.ph==='wind'&&a.wind-a.t<.35))){if(c==='stun'){if(r()<b.pays*.35)f.act('U')}else if(c==='act'&&f.E.t>.35+b.rt&&(f.E.pc||0)<2){if(r()<b.pays*.08)f.act('U')}else if((c==='back')&&(f.E.pc||0)<1&&r()<b.pays*.03)f.act('U')}
   if((f.dishes>0||f.banners.length)&&!f.As.length&&f.M.lock<=0&&r()<.10*b.sp)f.act(r()<.5?'L':'R')}}
 return{win:f.over==='win',t:f.time,...f.stat,round:f.round}}
if(process.argv[1].endsWith('sim.mjs')){const N=+(process.argv[2]||200),diffs=(process.argv[3]||'1').split(',').map(Number);for(const df of diffs){console.log('難度',['客套','真搶','翻臉'][df]);for(let i=0;i<9;i++){let s=FOES[i].n.padEnd(6,'　');for(const b of['noob','norm','pro','mash']){let w=0,t=0,h=0,p=0;for(let k=0;k<N;k++){const q=run(i,df,b,k*31+i*7+1);w+=q.win;t+=q.t;h+=q.hit;p+=q.pf}s+=` ${b} ${(w/N*100).toFixed(0).padStart(3)}% ${(t/N).toFixed(0)}秒 挨${(h/N).toFixed(1)}`}console.log(s)}}}

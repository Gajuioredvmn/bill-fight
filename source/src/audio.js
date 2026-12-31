// 聲音：配樂、音效、配音（配音音量給對嘴用）
import {S} from './stage.js';
let ac,mus,sfx,voi,mix_,an,buf,meta={};const packs={};export const AU={vol:{m:.55,s:.9,v:1},on:true,cur:{},meta:()=>meta};
export async function metaLoad(){try{meta=await(await fetch(S.base+'voice.json')).json()}catch(e){meta={}}}
export function unlock(){if(!ac){try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}const C=window.AudioContext||window.webkitAudioContext;if(!C)return;ac=new C({latencyHint:'interactive'});AU.ac=ac;mix_=ac.createDynamicsCompressor();mix_.threshold.value=-14;mix_.ratio.value=5;mix_.attack.value=.004;mix_.release.value=.16;const g=ac.createGain();g.gain.value=1.05;mix_.connect(g).connect(ac.destination);mus=ac.createGain();sfx=ac.createGain();voi=ac.createGain();mus.connect(mix_);sfx.connect(mix_);voi.connect(mix_);apply()}if(ac.state!=='running')ac.resume?.();return ac}
const dec=b=>new Promise(r=>{try{const p=ac.decodeAudioData(b,r,()=>r(null));p&&p.catch&&p.catch(()=>{})}catch(e){r(null)}});
export function apply(){if(!ac)return;const t=ac.currentTime;mus.gain.setTargetAtTime(AU.vol.m*AU.vol.m*1.1*(AU.duck||1),t,.12);sfx.gain.setTargetAtTime(AU.vol.s,t,.02);voi.gain.setTargetAtTime(AU.vol.v*1.25,t,.02)}
export async function pack(n){if(packs[n])return packs[n];if(!ac||(n!=='sfx'&&!meta[n]))return null;return packs[n]=(async()=>{try{const b=await(await fetch(S.base+(n==='sfx'?'sfx':'v_'+n)+'.mp3')).arrayBuffer();const u=await dec(b);packs[n].b=u;return u}catch(e){return null}})()}
export function dropPacks(keep){for(const k in packs)if(!keep.includes(k)&&k!=='sfx')delete packs[k]}
// 音效
let sm=null;export function setSfx(m){sm=m}
export function s(n,o={}){if(!ac||!AU.on||ac.state!=='running')return;const p=packs.sfx,m=meta.sfx;if(!p||!p.b||!m||!m[n])return;const L=m[n],q=L[Math.random()*L.length|0],x=ac.createBufferSource(),g=ac.createGain();x.buffer=p.b;x.playbackRate.value=(o.r||1)*(1+(Math.random()-.5)*(o.j??.06));g.gain.value=(o.v??1);let d=g;if(o.p){const pn=ac.createStereoPanner?.();if(pn){pn.pan.value=o.p;g.connect(pn);d=pn}}x.connect(g);d.connect(sfx);x.start(ac.currentTime+(o.d||0),q[0],q[1]+.02);return x}
// 配音：同一個人一次一句；優先權高的蓋掉低的
const bag={};export const VO={sub:null,last:{}};
export function lineOf(who,key){const L=meta[who]?.[key];if(!L||!L.length)return null;const k=who+key;let b=bag[k];if(!b||!b.length){b=L.map((_,i)=>i).sort(()=>Math.random()-.5);if(b.length>1&&b[b.length-1]===VO.last[k])b.reverse();bag[k]=b}const i=b.pop();VO.last[k]=i;return L[i]}
export function v(who,key,o={}){const ch=o.ch||who,c=AU.cur[ch],now=performance.now()/1000;if(c&&now<c.end&&(o.pr||0)<=c.pr&&!o.force)return 0;const L=o.line||lineOf(who,key);if(!L)return 0;if(c)hush(ch);const [t0,d,txt,em,vi]=L,p=packs[who];const e={end:now+d+(o.gap??.25),pr:o.pr||0,txt,who,key,d,t0:now,em,vi};AU.cur[ch]=e;if(t0>=0&&p&&p.b&&ac&&ac.state==='running'&&AU.on){const x=ac.createBufferSource(),g=ac.createGain();x.buffer=p.b;x.playbackRate.value=o.r||1;g.gain.value=o.v??1;x.connect(g);if(!o.mute){const a=e.an=ac.createAnalyser();a.fftSize=512;e.buf=new Uint8Array(512);g.connect(a)}g.connect(voi);x.start(0,t0,d+.05);e.x=x;e.g=g}if(!o.nosub)VO.sub&&VO.sub(txt,who,d,o);return d}
export function hush(ch){const c=AU.cur[ch];if(c){try{c.g&&c.g.gain.setTargetAtTime(0,ac.currentTime,.02);c.x&&c.x.stop(ac.currentTime+.09)}catch(e){}c.end=0}}
export function hushAll(){for(const k in AU.cur)hush(k)}
export function talking(ch){const c=AU.cur[ch];return c&&performance.now()/1000<c.end-.2}
// 現在這個人自己在講哪一句（旁白代講的不算）
export function now(ch,who){const c=AU.cur[ch];return c&&c.who!=='nar'&&(!who||c.who===who)&&performance.now()/1000<c.end-.2?c:null}
export function amp(ch){const c=AU.cur[ch];if(!c||c.who==='nar')return 0;const n=performance.now()/1000;if(n>c.end-.2)return 0;if(!c.an){const t=n-c.t0;return .35+.35*Math.sin(t*19)*Math.sin(t*7.3)}c.an.getByteTimeDomainData(c.buf);let q=0;for(let i=0;i<512;i+=4){const z=(c.buf[i]-128)/128;q+=z*z}return Math.min(1,Math.sqrt(q/128)*4.6)}
// 配樂
let mu={};export async function music(n,o={}){if(!ac)return;if(mu.n===n)return;const old=mu;if(old.g){old.g.gain.setTargetAtTime(0,ac.currentTime,.35);setTimeout(()=>{try{old.x.stop()}catch(e){}},1600)}const me=mu={n};if(!n)return;try{const c=await caches_(n);if(mu!==me||!c)return;const x=ac.createBufferSource(),g=ac.createGain();x.buffer=c;x.loop=o.loop!==false;const L=meta.music?.[n];if(L){x.loopStart=L[0];x.loopEnd=L[1]}g.gain.value=0;g.gain.setTargetAtTime(o.v??1,ac.currentTime,.25);x.connect(g).connect(mus);x.start(0,L?L[0]+.075:0);me.x=x;me.g=g}catch(e){}}
const mb={};async function caches_(n){if(mb[n])return mb[n];const b=await(await fetch(S.base+'m_'+n+'.mp3')).arrayBuffer();const u=await dec(b);for(const k in mb)delete mb[k];mb[n]=u;return u}
export function musicRate(r){if(mu.x)mu.x.playbackRate.setTargetAtTime(r,ac.currentTime,.2)}
export function duck(k){AU.duck=k;apply()}
export function suspend(){ac?.suspend?.()}export function resume(){ac?.resume?.()}

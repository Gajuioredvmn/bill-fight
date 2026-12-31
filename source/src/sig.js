// 每個人的口頭禪、招牌手勢、獨門絕招的名字，還有表情
import {clamp,mix,ease} from './stage.js';
const S_=Math.sin,abs=Math.abs;
// ---- 表情：臉＋頭怎麼動（th 點頭 轉頭 歪頭，look 看哪邊，w 晃的樣子，q 頭的大小）----
export const EMO={
 smirk:{f:{smile:.55,browL:1,squint:.4},h:[-.02,.05,.10]},
 cackle:{f:{smile:1,open:.95,teeth:1,squint:.75,browDown:.45},h:[-.20,0,.05],w:t=>[S_(t*32)*.045,0,S_(t*16)*.03],q:1.06},
 gloat:{f:{smile:.95,blinkL:.62,blinkR:.62,browUp:1},h:[-.16,-.08,.08],w:t=>[0,S_(t*3)*.05,0]},
 wink:{f:{blinkR:1.1,smile:1,browUp:.6,open:.18,teeth:.4},h:[.02,-.08,-.16],q:1.04},
 sus:{f:{squint:.9,browL:1.1,press:.7,frown:.3},h:[.10,.10,.10],look:t=>[S_(t*5)*.35,.05]},
 rage:{f:{browDown:1.25,teeth:1.1,sneer:1.1,squint:.35,wide:.35},h:[.10,0,0],w:t=>[S_(t*47)*.012,S_(t*41)*.014,0],q:1.07},
 panic:{f:{wide:1.25,browSad:1.1,open:.55,teeth:.6},h:[-.06,0,0],w:t=>[0,S_(t*24)*.05,0],look:t=>[S_(t*17)*.45,0],q:.97},
 gulp:{f:{press:.9,wide:.8,browSad:1,puff:.35},h:[.02,0,0],w:t=>[t<.5?S_(t/.5*Math.PI)*.10:0,0,0],look:()=>[0,.2]},
 sulk:{f:{puff:1.15,frown:1,browDown:.6},h:[.08,.20,.05],look:()=>[.35,.05]},
 pout:{f:{oo:.8,frown:.6,browSad:.8,puff:.5},h:[.06,0,-.10]},
 wow:{f:{wide:1.2,browUp:1.25,oo:1,open:.4},h:[-.10,0,0],q:1.05},
 sob:{f:{browSad:1.25,frown:1.1,squint:.6,open:.3},h:[.06,0,.05],w:t=>[0,0,S_(t*20)*.02]},
 side:{f:{press:.5,smile:.35,browL:.5},h:[.0,.12,0],look:()=>[-.5,.02]},
 cringe:{f:{teeth:1.2,browSad:1,squint:.7,blinkL:.5},h:[-.04,.10,.12]},
 dead:{f:{blinkL:.48,blinkR:.48,press:.25},h:[.0,0,0]},
 sniff:{f:{sneer:1.1,browL:.7,frown:.4,squint:.3},h:[-.12,.10,.04]},
 hoho:{f:{smile:1.1,blinkL:1,blinkR:1,open:.45,teeth:.4},h:[-.10,0,0],w:t=>[S_(t*26)*.035,0,S_(t*7)*.05]},
 awe:{f:{wide:1.25,browUp:1.25,open:1.1},h:[-.08,0,0],q:1.05},
 whist:{f:{oo:1.1,browUp:.8},h:[-.08,.16,.06],w:t=>[0,S_(t*6)*.05,S_(t*6)*.04],look:t=>[.45,-.15]},
 drunk:{f:{blinkL:.45,blinkR:.75,smile:.8,open:.2,browUp:.5},h:[.06,0,.14],w:t=>[0,0,S_(t*3)*.10]},
 flutter:{f:{smile:.8,browUp:.6},h:[.05,-.10,-.12],w:t=>[0,0,0],bl:1},
 glare:{f:{browDown:1.1,squint:.55,press:.8},h:[.12,0,0],q:1.05},
 twitch:{f:{browL:1.2,wide:.35,press:.7},h:[0,0,0],w:t=>[0,0,S_(t*50)*.010]},
 melt:{f:{smile:1.1,browSad:.6,squint:.5},h:[.04,0,.12]},
 // 講話時用的（跟著台詞的情緒走；g＝會動的臉）
 beam:{f:{smile:1.1,teeth:.5,browUp:.7},h:[-.04,0,.06],q:1.02},
 hearty:{f:{smile:1.15,teeth:.8,browUp:.6,squint:.35},h:[-.10,0,.05],w:t=>[S_(t*9)*.035,0,S_(t*4.5)*.05],q:1.03},
 tease:{f:{smile:.85,squint:.4},g:t=>({browL:.5+.7*abs(S_(t*7)),browUp:.35*abs(S_(t*7))}),h:[.0,-.10,-.12]},
 scold:{f:{browDown:1.15,sneer:.5,teeth:.55,wide:.15},h:[.10,0,0],w:t=>[abs(S_(t*8))*.07,0,S_(t*4)*.03],q:1.05},
 plead:{f:{browSad:1.3,wide:.55,frown:.55,oo:.25},h:[.10,0,-.14],w:t=>[0,S_(t*3)*.05,0],look:()=>[0,-.05]},
 awk:{f:{smile:.7,teeth:.9,browSad:.9,squint:.15},h:[.04,.10,.10],look:t=>[S_(t*6)>0?.38:-.25,.0]},
 sigh:{f:{blinkL:.42,blinkR:.42,browSad:.6,frown:.35},g:t=>({puff:t<.35?.9:0,oo:t>=.35&&t<.8?.5:0}),h:[.10,0,.08]},
 puzz:{f:{browL:1.3,squint:.25,frown:.25,oo:.2},h:[.0,.06,.20],look:t=>[S_(t*2.6)*.25,-.12]},
 think2:{f:{browL:.8,press:.5,squint:.35},h:[-.06,.10,.06],look:t=>[.25+.1*S_(t*3),-.24]},
 gossip:{f:{smile:.6,browL:.9,squint:.35,oo:.2},h:[.10,.14,.08],look:t=>[t%1.2<.45?.42:0,.02]},
 shy:{f:{smile:.75,browSad:.9,squint:.35},h:[.14,.14,.10],look:t=>[t%1.6<1?.32:-.02,t%1.6<1?.24:.04]},
 away:{f:{smile:.55,browSad:.5,squint:.15},h:[-.06,.16,.05],look:()=>[.34,-.18]},
 firm:{f:{browDown:.45,press:.25,wide:.2,browL:.25},h:[.05,0,0],q:1.02},
 cool:{f:{squint:.28,browL:.35,press:.2},h:[-.04,-.05,.05]},
 press:{f:{press:1.1,puff:.6,browUp:.5,squint:.4},h:[.06,.08,0],w:t=>[S_(t*30)*.012,0,0]},
 ouch2:{f:{squint:.9,browSad:1.1,teeth:1,blinkR:.55,frown:.4},h:[.04,.10,.14],w:t=>[0,S_(t*26)*.05*Math.exp(-t*2),0],q:.97},
 doze:{f:{blinkL:.82,blinkR:.88,smile:.35,oo:.1},h:[.16,0,.14],w:t=>[S_(t*2)*.06,0,S_(t*1.3)*.06]},
 sneeze:{f:{},g:t=>t<.18?{browUp:1,open:.5,blinkL:.6,blinkR:.6,sneer:.8}:{blinkL:1,blinkR:1,browDown:1,oo:.9,teeth:.4},h:[0,0,0],w:t=>[t<.18?-.18:.24*Math.exp(-(t-.18)*3),0,0]},
 yellhappy:{f:{open:1,teeth:.7,browUp:1,wide:.5,smile:.6},h:[-.08,0,0],q:1.06},yell:{f:{open:1.05,teeth:.8,browDown:1,wide:.35},h:[.06,0,0],q:1.06}};
// 每個人會用的臉：u 他佔上風、m 平常、d 他快輸了、x 被你拆招（愈後面愈激動）、o 得手
export const REP={
 ade:{u:['cackle','wink','gloat'],m:['smirk','wink','side','whist'],d:['gulp','cringe','panic'],x:['wow','cringe','gulp','panic'],o:['cackle','wink']},
 qi:{u:['cackle','flutter','wow'],m:['pout','wink','flutter','side'],d:['sob','panic','pout'],x:['wow','pout','sob','rage'],o:['cackle','wink']},
 yi:{u:['hoho','gloat','cackle'],m:['side','whist','smirk','wow'],d:['panic','cringe','whist'],x:['awe','cringe','whist','panic'],o:['hoho','gloat']},
 jiu:{u:['cackle','hoho','drunk'],m:['drunk','hoho','wink','sniff'],d:['sulk','rage','drunk'],x:['wow','sulk','rage','drunk'],o:['cackle','hoho']},
 lin:{u:['smirk','gloat','side'],m:['sus','dead','side','smirk'],d:['sniff','twitch','gulp'],x:['twitch','sniff','glare','wow'],o:['smirk','gloat']},
 hao:{u:['cackle','gloat','sniff'],m:['smirk','sniff','sus','glare'],d:['panic','rage','cringe'],x:['wow','glare','rage','panic'],o:['cackle','gloat']},
 bo:{u:['dead','sniff'],m:['dead','sus','glare'],d:['twitch','glare','wow'],x:['twitch','glare','twitch','awe'],o:['smirk','sniff']},
 ma:{u:['hoho','wink','melt'],m:['hoho','side','sus','melt'],d:['pout','sob','wow'],x:['wow','pout','sob','melt'],o:['hoho','wink']},
 nv:{u:['cackle','gloat','smirk'],m:['sniff','sus','smirk','glare'],d:['rage','panic','wow'],x:['wow','glare','rage','awe'],o:['cackle','gloat']}};
// ---- 招牌手勢：g(人, 秒, 力氣 0~1)。力氣小＝做不下去的樣子 ----
const beat=(t,p,a=.35)=>{const u=(t%p)/p;return u<a?ease.i(u/a):1-ease.o((u-a)/(1-a))};// 0→1 打下去→0
const rs=a=>a.side?a.o('R',[.262,.060,-.14],[-.02,0,1],[0,-1,0],'rest',[1,.2,0],16):a.rest('R');// 桌上擺滿東西的時候，手放旁邊
export const SIG={
 ade:{cp:'我來我來！',ult:'鞋底私房錢',c:'#7fd0ff',c2:'#2f8fe0',p:.34,snd:'slap',e:'yellhappy',g(a,t,k){const b=beat(t,.34)*k;a.o('R',[.060,.175+.01*(1-b),mix(.0,-.058,b)],[-.80,.52,.10],[-.10,-.15,-1],'palm',[1,-.45,.25],34);a.put('R',null);a.o('L',[.20,.17,-.02],[.10,.50,.85],[-.35,.75,.5],'palm',[1,-.6,-.1],14);a.put('L',null);a.tl.set(-.02-.05*b*k,0,0);a.th.set(-.10*k,0,.06)}},
 qi:{cp:'嗶一下嘛！',ult:'閃光自拍',c:'#ffe05a',c2:'#ff8fb8',p:.5,snd:'pop',e:'wink',g(a,t,k){const m=a.at('eyeL',[.080,-.050+.012*S_(t*13)*k,.060],'L');a.o('L',k>.6?m:[m[0]+.05,m[1]-.10,m[2]],[-.12,.95,.10],[-.2,.1,1],'v',[1,-.8,0],20);a.put('L',null);a.th.set(-.05,-.12,-.18*k);a.tl.set(.08,0,-.08*k)}},
 yi:{cp:'哎唷，三八啦！',ult:'赤腳神行',c:'#ff9ac8',c2:'#e0408a',p:.36,snd:'cloth',e:'hoho',g(a,t,k){const b=beat(t,.36,.4)*k,m=a.at('mouth',[.090,-.108,.080],'R');a.o('L',[.122,mix(.300,.235,b),mix(.03,.105,b)],[-.10,mix(.92,.48,b),mix(.25,.85,b)],[-.1,mix(-.25,-.80,b),mix(.95,.50,b)],'relax',[1,-.7,0],30);a.o('R',m,[-.70,.62,.12],[-.30,-.05,-.95],'relax',[1,-.55,.1],15);a.put('L',null);a.put('R',null);a.tl.set(.05,-.10*k,-.05);a.th.set(-.06,.10,.12*k)}},
 jiu:{cp:'收下就對了！',ult:'八方塞錢',c:'#ffb04a',c2:'#e0501a',p:.5,snd:'slapP',e:'yellhappy',g(a,t,k){const b=beat(t,.5,.3)*k;a.o('L',[.13,.20+.01*b,mix(-.02,.085,b)],[-.65,.25,.60],[-.55,-.45,-.6],'thumb',[1,-.7,0],30);rs(a);a.put('L',null);a.put('R',null);a.tl.set(.12+.10*b,-.08,.06);a.th.set(-.10,0,.10)}},
 lin:{cp:'分清楚。',ult:'越線條款',c:'#e8f0ff',c2:'#7f9ce0',p:.42,snd:'tear',e:'smirk',g(a,t,k){const b=beat(t,.42,.3)*k;a.o('L',[.125,.245,.0],[-.62,.45,.62],[-.35,.55,-.72],b>.55?'point':'v',[1,-.65,.1],22);rs(a);a.put('L',null);a.put('R',null);a.th.set(.05,-.10*k,.06);a.tl.set(.12,0,0)}},
 hao:{cp:'全部算我的！',ult:'震桌神掌',c:'#ffe14a',c2:'#ff8a1a',p:.40,snd:'bump',e:'gloat',g(a,t,k){const b=beat(t,.40,.35)*k;a.o('L',[.135,.215,mix(.03,-.015,b)],[-.35,.86,.35],[-.905,-.395,.067],'thumb',[1,-.7,.1],32);rs(a);a.put('L',null);a.put('R',null);a.tl.set(-.06*k,.0,0);a.th.set(-.18*k,.05,.0)}},
 bo:{cp:'嗯。',ult:'關燈居合',c:'#f0e8d8',c2:'#b89a6a',p:.62,snd:'tok',e:'glare',g(a,t,k){const b=beat(t,.62,.22)*k;a.o('R',[.105,mix(.080,.054,b),-.045],[-.25,mix(-.02,-.22,b),1],[0,-1,-.15],'tap',[1,-.4,.1],40);a.rest('L');a.put('L',null);a.put('R',null);a.tl.set(.16,0,0);a.th.set(.06,0,0)}},
 ma:{cp:'乖孫，聽話。',ult:'雞腿封眼',c:'#ffd0dc',c2:'#ff7a96',p:.55,snd:'soft',e:'hoho',cam:1,g(a,t,k){const b=beat(t,.55,.4)*k;a.o('L',[.098,mix(.335,.285,b),mix(.185,.220,b)],[-.16,mix(.90,.62,b),mix(.42,.78,b)],[-.10,mix(-.42,-.78,b),mix(.90,.62,b)],'palm',[1,-.75,-.05],20);rs(a);a.put('L',null);a.put('R',null);a.tl.set(.30,0,0);a.th.set(-.10,0,.08*S_(t*3))}},
 nv:{cp:'講不聽！',ult:'鐵門斷後',c:'#ff8a7a',c2:'#d8202c',p:.46,snd:'tok',e:'yell',cam:1,g(a,t,k){const b=beat(t,.46,.35)*k;a.o('L',[.135,mix(.325,.265,b),mix(-.01,.06,b)],[-.25,mix(.90,.45,b),mix(.35,.88,b)],[-.70,mix(-.10,-.30,b),mix(.55,.40,b)],'fist',[1,-.8,0],32);a.put('L','ladle');a.o('R',[.268,-.045,-.30],[-.92,-.30,.10],[-.1,-.2,-1],'fist',[1,.30,-.10]);a.put('R',null);a.tl.set(.20,0,0);a.th.set(.02,0,.0)}}};

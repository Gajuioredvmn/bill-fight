# 每一攤快轉打完（不畫圖），看有沒有錯誤、多久、結果
from flow import *
import json
f=Flow(save=json.dumps(dict(prog=9,learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['ade','hao'],seen=dict(op=1,tut=1))),quiet=True)
for i in [int(x) for x in sys.argv[1].split(',')]:
    f.ev("i=>{T_.bot=2;window.R_=null;T_.G.f=null;T_.playStage(i).then(r=>window.R_=r)}",i); f.g.wait_for_timeout(2500); t=0; last=None
    while t<240:
        f.run(3); t+=3; f.ev("()=>{const b=document.querySelector('.rep');if(b)b.dispatchEvent(new Event('click'))}")
        s=f.ev("()=>{const f=T_.G.f;return [f?f.d.id:0,f?+f.bar.toFixed(0):0,f?f.round:0,f?f.over:0,f?+f.time.toFixed(0):0,!!document.querySelector('.rcpt,#ls'),f?JSON.stringify(f.stat):'']}")
        if s[5]: break
    print(i,s[:5],s[6],'總共',t,'秒',[e for e in f.errs if '404' not in e and 'load resource' not in e][-3:],flush=True); 
    print(f.ev("()=>{const b=document.querySelector('.foot .c,#ls .c');if(b)b.click();return [!!b,[...document.querySelectorAll('.scr')].map(e=>e.id).join()]}")); f.g.wait_for_timeout(500); f.run(1); print(f.ev("()=>[...document.querySelectorAll('.scr')].map(e=>e.id).join()+' '+window.R_"))
f.close()

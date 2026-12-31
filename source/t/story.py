# 開場、看板、每關前情、發票的截圖   story.py 哪些關
from flow import *
import json
ids=[int(x) for x in sys.argv[1].split(',')]
f=Flow(390,844,save=json.dumps(dict(prog=9,learned=['ade'],load=[],seen=dict(tut=1,cd=dict(rule3=1)))),quiet=True)
f.run(.5)
if 'op' in sys.argv:
    f.ev("()=>document.querySelector('#title .plank.a').click()"); f.g.wait_for_timeout(900)
    last=''
    for k in range(120):
        f.run(.3); s=f.ev("()=>document.querySelector('#op .big')?.textContent||''")
        if not s and last: break
        if s!=last: last=s; f.run(1.3); f.g.wait_for_timeout(1500); f.snap(s[:12])
    f.g.wait_for_timeout(700); f.run(1)
    for i in ids:
        f.ev("async i=>{const w=document.querySelector('#wall');w?.remove();T_.G.mode='menu';(T_.wall||window.wall)?.(i)}",i); f.g.wait_for_timeout(500); f.run(.6); f.snap(f'看板{i}')
else:
    i=ids[0]
    if 1:
        f.ev("i=>{document.querySelector('#title')?.remove();document.querySelectorAll('.scr').forEach(e=>e.remove());T_.playStage(i)}",i); f.g.wait_for_timeout(1500); last='';n=0
        for k in range(120):
            f.run(.25); s=f.ev("()=>document.querySelector('#cine .ln')?.textContent||(document.querySelector('#cine .pst')?'P':'')")
            if s!=last and s: last=s; f.run(.7); f.snap(f'{i} {s[:10]}'); n+=1
            if last=='P': break
f.save('/tmp/st_%s.jpg'%('op' if 'op' in sys.argv else i),cols=7,sc=.7); f.close()

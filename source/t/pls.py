from flow import *
import pen,json
f=None
for i in range(9):
    f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,diff=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
    f.ev("i=>{document.querySelector('#title')?.remove();T_.playStage(i)}",i); f.g.wait_for_timeout(1800)
    for k in range(60):
        f.run(.3); f.g.wait_for_timeout(15)
        if f.ev("()=>!!(T_.G.f&&T_.G.f.kill&&T_.G.live)"): break
        if k%4==3: f.g.mouse.click(206,200)
    f.run(3); f.ev("()=>T_.G.f.kill('lose')"); W={}; n=0
    for t in range(22):
        f.run(.3); 
        if f.ev("()=>!!document.querySelector('#ls')"): break
        for r in pen.check(f):
            k=(r[1],r[2]); W[k]=max(W.get(k,0),r[0])
        if t in(3,9): f.snap(f'{i} 輸 {t*.3:.1f}')
    print(i,sorted(W.items(),key=lambda x:-x[1])[:5]); 
    globals().setdefault('A',[]).extend(f.fr); f.fr=[]; 
    if i<8: f.close()
f.fr=A; f.save('pls.jpg',9,.5); f.close()

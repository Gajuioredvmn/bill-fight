# 開場演出：每個人兩個鏡頭，每 .25 秒量一次
from flow import *
import pen,json
out=sys.argv[2]
for i in map(int,sys.argv[1].split(',')):
    f=Flow(412,762,save=json.dumps(dict(prog=9,end=1,seen=dict(op=1)))); f.g.wait_for_timeout(200)
    f.ev("(i)=>{document.querySelector('#title')?.remove();T_.playStage(i)}",i); f.g.wait_for_timeout(1800); W={}; n=0; seen=''
    for t in range(60):
        f.run(.2,1/60); s=f.ev("()=>{const l=document.querySelector('#cine .ln');return document.querySelector('.pst')?'海報':l?l.textContent:(document.querySelector('#cine')?'…':'開打')}")
        if s=='開打': break
        if s=='海報' and seen!='海報': f.snap('海報')
        seen=s
        if s=='海報': continue
        R=pen.check(f)
        for r in R:
            k=(s[:8],r[1],r[2]); W[k]=max(W.get(k,0),r[0])
        if t%8==3 and n<4: f.snap(f'{t*.2:.1f}'); n+=1
    print('==',i); [print(v,*k) for k,v in sorted(W.items(),key=lambda x:-x[1])]
    f.save(f'{out}{i}.jpg',6,.6); f.close()

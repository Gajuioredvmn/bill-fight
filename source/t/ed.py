from flow import *
import json
T=float(sys.argv[1]); bot=int(sys.argv[2]); ev=int(sys.argv[3]) if len(sys.argv)>3 else 6
sv=dict(prog=9,end=1,learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=1))
f=Flow(save=json.dumps(sv)); f.g.wait_for_timeout(300); f.ev(f"()=>{{T_.bot={bot};T_.br={sys.argv[4]};T_.bv={sys.argv[5]}}}"); f.tap('#title .b'); f.g.wait_for_timeout(700); f.snap('說明'); f.tap('#ew .a'); f.g.wait_for_timeout(2500)
k=0;t=0
try:
    while t<T:
        f.run(.4); t+=.4; k+=1; f.g.wait_for_timeout(25)
        if f.ev("()=>!!document.querySelector('#mn .opt')"): f.snap('加點'); f.ev("()=>document.querySelector('#mn .opt').click()"); f.g.wait_for_timeout(900); 
        if f.ev("()=>!!document.querySelector('#ee')"): f.g.wait_for_timeout(500); f.snap('結帳'); break
        if k%ev==0: f.snap(f'{t:.0f}')
except Exception as e: print('例外',str(e)[:900])
f.save('a.jpg',10,.5); f.close()

from flow import *
import pen,json,time
f=Flow(412,762,save=json.dumps(dict(prog=9,seen=dict(op=1)))); f.ev('()=>T_.loadStage(T_.FOES[1],{})'); f.g.wait_for_timeout(800); f.run(.5)
for _ in range(3):
    a=time.time(); D=f.ev(pen.DUMP); b=time.time(); S=pen.parts(D); c=time.time(); R=pen.check(f); d=time.time(); print(round(b-a,2),round(c-b,2),round(d-c,2),[(r[0],r[1],r[2]) for r in R])
a=time.time(); f.run(.35,1/60); print('run',time.time()-a); f.close()

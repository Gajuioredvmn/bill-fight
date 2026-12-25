from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=9,end=1,diff=1,learned=[],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(200); f.ev("()=>{document.querySelector('#title')?.remove()}")
f.ev("()=>{const d=T_.FOES[7];(async()=>{await T_.loadStage(d,{});T_.G.hud.show();await T_.stage(d,{run:async p=>{T_.G.V.a.rest('L');p.act(A=>{A.o('L',[.03,.12,-.02],[-.04,-.10,1],[0,-1,-.1],'rest',[1,0,0],30);A.o('R',[.03,.12,.05],[-.04,-.10,1],[0,-1,-.1],'rest',[1,0,0],30)});await p.wait(9)}})})()}"); f.g.wait_for_timeout(1500)
f.run(1); 
im=[]
for k in range(4): f.run(.3); f.snap()
f.fr=[x.crop((150,300,390,520)).resize((720,660)) for x in f.fr]; f.save('c.jpg',2,1); f.close()

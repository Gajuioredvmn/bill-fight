# 結局：每隔幾秒一張
from flow import *
import json
f=Flow(300,560,save=json.dumps(dict(prog=9,end=0,diff=1,seen=dict(op=1,tut=1)))); f.g.wait_for_timeout(200)
f.ev("()=>{document.querySelector('#title')?.remove();(async()=>{await T_.loadStage(T_.FOES[8],{});await T_.ending()})()}"); f.g.wait_for_timeout(2500)
for k in range(24):
    f.run(1.6,1/30); f.g.wait_for_timeout(700); f.g.mouse.click(150,300); f.g.wait_for_timeout(250); f.snap(str(k))
f.save('/tmp/end.jpg',12,.6); f.close()

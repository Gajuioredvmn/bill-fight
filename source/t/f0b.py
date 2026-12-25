from flow import *
import json
f=Flow(save=json.dumps(dict(seen=dict(op=1)))); f.ev("()=>{document.querySelector('#title').remove();T_.playStage(0)}"); f.g.wait_for_timeout(2500); f.ev("()=>{T_.bot=1}"); f.run(1); f.g.wait_for_timeout(800); f.run(10.5)
for i in range(14): f.run(1.0); f.snap('t%d'%i)
f.save('a.jpg',7,.6); f.close()

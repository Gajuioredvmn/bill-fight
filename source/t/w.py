from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=3,learned=['ade','qi','yi'],load=['ade','qi'],seen=dict(op=1),best=dict(ade='A',qi='S',yi='B'),star=dict(ade=5,qi=7,yi=1),hi=dict(ade=5200,qi=12000,yi=9000)))); f.g.wait_for_timeout(300)
f.ev("()=>{document.querySelector('#title')?.remove();T_.wall(1)}"); f.g.wait_for_timeout(700); f.run(1); f.snap(); f.save('c.jpg',1,1); f.close()

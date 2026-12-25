from flow import *
import json
f=Flow(390,844,save=json.dumps(dict(prog=3,end=0,learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['bo','jiu'],seen=dict(op=1),best=dict(ade='A',qi='S'),star=dict(ade=5,qi=7),hi=dict(ade=5200,qi=8000)))); f.g.wait_for_timeout(300)
f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.5); f.snap('牆')
f.save('c.jpg',7,.9); f.close()

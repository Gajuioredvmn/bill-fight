from flow import *
import json
i=int(sys.argv[1]); out=sys.argv[2]; tm=[float(x) for x in sys.argv[3].split(',')]
sv=dict(prog=9,learned=['ade','qi','yi','jiu','lin','hao','bo','ma'],load=['ade','hao'],seen=dict(op=1,tut=1)); 
if len(sys.argv)>4: sv.update(json.loads(sys.argv[4]))
f=Flow(save=json.dumps(sv)); f.ev("i=>{T_.bot=2;T_.playStage(i).then(r=>window.R_=r)}",i); f.g.wait_for_timeout(3500); f.run(.2); t=.2
for x in tm: f.run(max(.02,x-t)); t=x; f.snap(str(x))
print(f.ev("()=>{const f=T_.G.f;return f?[f.d.id,f.bar,f.round,f.over,f.time,JSON.stringify(f.stat)]:null}")); f.save(out,6,.85); f.close()

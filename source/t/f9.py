from flow import *
import json
# 橫向＋真的用手指滑
sv=dict(prog=4,learned=['ade','qi','yi','jiu'],load=['ade','jiu'],seen=dict(op=1,tut=0))
f=Flow(844,390,save=json.dumps(sv)); f.g.wait_for_timeout(400); f.snap('橫標題'); f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.5); f.snap('橫看板'); 
f.ev("()=>{document.querySelector('#wall').remove();T_.playStage(0)}"); f.g.wait_for_timeout(2500); f.run(1); f.snap('橫預告'); 
for i in range(3): f.g.mouse.click(400,200); f.g.wait_for_timeout(150); f.run(.2); f.g.wait_for_timeout(150)
f.run(2.2); f.snap('橫對打')
def swipe(d):
    x,y=420,250; dx,dy={'L':(-90,0),'R':(90,0),'U':(0,-90),'D':(0,90)}[d]; f.g.mouse.move(x,y); f.g.mouse.down(); f.g.mouse.move(x+dx*.5,y+dy*.5); f.g.mouse.move(x+dx,y+dy); f.g.mouse.up()
log=[]
for i in range(140):
    f.run(.1); s=f.ev("()=>{const f=T_.G.f;if(!f||!T_.G.live)return null;const a=f.As[0];return [f.freeze||0,a?a.type:'',a?a.side:'',a?a.fe:0,a?a.ph:'',a?a.t/(a.ph==='go'?a.go:a.wind):0,f.open(),f.bar,f.stat.pf+f.stat.good]}")
    if not s: continue
    if s[4]=='go' and not s[3] and s[5]>.6: swipe(s[1]); log.append(s[1]); 
    elif s[6]=='stun' or (s[0] and not s[1]): swipe('U'); log.append('U')
    if len(f.fr)<9 and i%12==5: f.snap('滑%d'%i)
print(s,log[:30]); f.save('a.jpg',3,.8); f.close()

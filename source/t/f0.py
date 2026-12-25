from flow import *
f=Flow(); f.g.wait_for_timeout(300); f.tap('#title .a'); f.g.wait_for_timeout(600); f.run(1); f.snap('序1'); f.run(3); f.snap('序2'); f.run(3); f.snap('序3'); f.run(3.5); f.snap('序4'); f.run(7); f.g.wait_for_timeout(900); f.run(.5); f.snap('牆'); f.tap('#wall .go'); f.g.wait_for_timeout(2500)
f.ev("()=>{T_.bot=1}"); f.run(1); f.g.wait_for_timeout(1000); f.run(9); f.snap('a'); f.run(2); f.snap('b')
for i in range(6): f.run(1.2); f.snap('t%d'%i)
f.save('a.jpg',7,.7); f.close()

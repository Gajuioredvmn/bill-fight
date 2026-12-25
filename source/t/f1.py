from flow import *
f=Flow(); f.g.wait_for_timeout(500); f.snap('標題'); f.ev("()=>{T_.sv.seen.op=1}"); f.tap('#title .a'); f.g.wait_for_timeout(900); f.run(.5); f.snap('看板牆'); f.tap('#wall .go'); f.g.wait_for_timeout(2500); f.run(.6); f.g.wait_for_timeout(1500); f.run(.6); f.snap('預告1'); f.run(2.6); f.snap('預告2'); f.run(2.4); f.snap('看板'); f.run(2.4); f.snap('開場'); f.run(1.4); f.snap('第一回合'); f.run(1.6); f.snap('教學')
f.save('a.jpg',4,.85); f.close()

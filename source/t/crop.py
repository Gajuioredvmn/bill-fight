from lab import *
L=Lab(780,1688) if 0 else Lab(quiet=False); L.open(8); L.ev("()=>{state('ready',{});step(1.2,1/30);atk('L','R',{wind:.8,go:.6})}"); L.ev("step(1.34,1/60)"); L.snap('',(0,330,390,844)); L.ev("window.f.act('R')"); L.ev("step(.21,1/60)"); L.snap('',(0,330,390,844)); L.ev("step(.25,1/60)"); L.snap('',(0,330,390,844)); L.save('d.jpg',3); L.close()

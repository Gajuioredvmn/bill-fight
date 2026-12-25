from lab import *
L=Lab(1000,460,quiet=True); L.open(2,pals=True); L.ev("f.round=1;f.special('toilet')"); t=0
for x in (1.5,2.0,3.0,3.4,3.8,4.6): L.ev("t=>step(t,1/60)",x-t); t=x; L.snap(str(x),(200,0,800,460))
L.save('b.jpg',cols=3,sc=1); L.close()

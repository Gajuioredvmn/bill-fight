from audit import *
# 側面和後面看：laugh 的手、叉腰、疊手
L=Lab(quiet=True)
def cam(p,l,f=40): L.ev("([p,l,f])=>{const C=St.C;C.sway=0;C.p.set(...p);C.tp.copy(C.p);C.l.set(...l);C.tl.copy(C.l);C.f=C.tf=f;step(1/60)}",[p,l,f])
for i,a in ((0,'laugh'),(2,'laugh'),(3,'laugh'),(5,'laugh'),(5,'shades'),(8,'hands'),(0,'guard'),(7,'knit'),(4,'cold'),(4,'watch')):
    L.open(i); L.ev("a=>state(a==='guard'?a:'act',{act:a})",a); L.ev("step(1.1,1/30)")
    if a in('guard','knit','cold','watch'): cam([-.30,.42,.42],[0,.10,-.10],34)
    elif a=='hands': cam([.75,.35,.25],[0,.05,-.35],40)
    else: cam([.75,.55,-.75],[0,.38,-.38],38)
    L.snap(f"{i} {a}",(0,150,390,690))
L.save('c.jpg',cols=5,sc=.9); L.close()

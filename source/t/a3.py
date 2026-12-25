from lab import *
for (w,h,o) in ((390,844,'c.jpg'),(1000,460,'d.jpg')):
    L=Lab(w,h,quiet=True)
    for i in range(9):
        L.open(i); L.ev("V.a.show(false)"); L.ev("step(.5,1/30)"); L.snap(str(i),(0,150,390,600) if w==390 else None)
    L.save(o,cols=5 if w==390 else 3,sc=.9 if w==390 else .62); L.close()

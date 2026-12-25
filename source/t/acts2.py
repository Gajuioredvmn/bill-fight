from lab import *
A={0:'pocket,laugh,drink,point,phone,talk',1:'phone,sip,pose,type',2:'hair,tea,gossip,fan,laugh',3:'drink,laugh,eat,sway',4:'napkin,wine,watch,cold',5:'flex,cheers,shades,laugh,crack',6:'tea,close,tie',7:'knit,soup,look,smile',8:'wipe,ladle,scold,hands'}
L=Lab(quiet=True)
for i in [int(x) for x in sys.argv[1].split(',')]:
    L.open(i)
    for a in A[i].split(',')+['guard','!hurt','win']:
        if a=='!hurt': L.ev("()=>{state('stun',{left:3});V.a.hs='L';V.a.fling('L',1);if(V.d.id==='hao')V.sunFly(1)}")
        elif a in('guard','win'): L.ev("a=>state(a)",a)
        else: L.ev("a=>state('act',{act:a})",a)
        L.ev("step(1.05,1/30)"); L.ev("FXM.clearFx()"); L.snap(a,(0,60,390,640))
L.save(sys.argv[2],cols=8,sc=.6); L.close()

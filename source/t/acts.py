from lab import *
i=int(sys.argv[1]); L=Lab(quiet=False); print(L.open(i))
acts=sys.argv[3].split(',')
for a in acts:
    if a.startswith('!'): L.ev("a=>{state('stun',{left:3});V.a.hs='L';V.a.fling('L',1)}",a)
    elif a in('guard','ready','win'): L.ev("a=>state(a)",a)
    else: L.ev("a=>state('act',{act:a})",a)
    L.ev("step(.9,1/30)"); L.snap(a)
L.save(sys.argv[2],cols=int(sys.argv[4]) if len(sys.argv)>4 else 6); L.close()

from audit import *
L=Lab(quiet=True); L.ev(JS); L.ev(AUD)
for i in (0,3,6,8):
    L.open(i); L.ev("hmap()"); L.ev("a=>state(a)",'ready'); L.ev("step(1.2,1/30)")
    print(L.ev('''()=>{const bn=V.a.c.H.bones,a=V.a;let o={};for(const [x,y,z,b] of verts()){const n=bn[b];if(!/arm|wrist|finger|clav|metac/.test(n))continue;if(y<-.002&&St.inTb(x,z)){const q=o[n]=o[n]||[0,0,0,0,0];q[0]++;if(y<q[1]){q[1]=+y.toFixed(3);q[2]=+x.toFixed(3);q[3]=+z.toFixed(3)}}}const h=a.h.L,e=a.r.arm.L.elbow.clone().add(a.root.position);return JSON.stringify([V.d.id,o,'P',h.P.toArray().map(v=>+v.toFixed(3)),'E',e.toArray().map(v=>+v.toFixed(3)),'root',a.root.position.toArray().map(v=>+v.toFixed(3)),'dip',a.dip('L',h)])}'''))
L.close()

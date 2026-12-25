from clip import *
L=Lab(quiet=True); L.ev(JS); out={}
for i in range(9):
    L.open(i); r=[]
    id=L.ev("V.d.id")
    for lx in (-.05,.05,.15,.25,.35,.45):
        r.append(L.ev('''lx=>{const a=V.a,B=a.r;a.root.position.set(0,a.st.y,0);a.root.rotation.y=0;B.lean.set(lx,0,0);B.breath=1;B.body();const bn=a.c.H.bones;let hi=-9,h2=-9,wd=0;for(const p of verts()){if(/arm|wrist|finger|clav|metac/.test(bn[p[3]]))continue;if(p[1]<.012&&p[1]>-.40){hi=Math.max(hi,p[2])}}return +hi.toFixed(3)}''',lx))
    out[id]=r; print(id,r)
L.close()

from lab import *
import json
JS='''()=>{window.verts=()=>{const a=V.a,m=a.c.mesh,g=m.geometry,n=g.attributes.position.count,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,bn=a.c.H.bones,v=new St.T.Vector3();a.root.updateMatrixWorld(true);const out=[];for(let i=0;i<n;i++){let b=0,w=0;for(let k=0;k<4;k++)if(sw.getComponent(i,k)>w){w=sw.getComponent(i,k);b=si.getComponent(i,k)}m.getVertexPosition(i,v);v.applyMatrix4(m.matrixWorld);out.push([v.x,v.y,v.z,b])}return out}}'''
if __name__=='__main__':
    L=Lab(quiet=True); L.ev(JS)
    for i in range(9):
        id=L.open(i); L.ev("a=>state('act',{act:a})",'talk'); L.ev("step(.8,1/30)")
        r=L.ev('''()=>{const bn=V.a.c.H.bones,v=verts(),R=(f)=>{let lo=9,hi=-9;for(const p of v)if(f(p)){lo=Math.min(lo,p[2]);hi=Math.max(hi,p[2])}return[lo.toFixed(3),hi.toFixed(3)]};const body=p=>!/arm|wrist|finger|clav|metac/.test(bn[p[3]]);let lx=9,hx=-9,ly=9;for(const p of v)if(body(p)){ly=Math.min(ly,p[1]);if(Math.abs(p[1])<.02){lx=Math.min(lx,p[0]);hx=Math.max(hx,p[0])}}return{id:V.d.id,ly,wx:[lx,hx],z:[-.2,-.15,-.1,-.05,0,.05,.1,.15].map(y=>[y,...R(p=>body(p)&&Math.abs(p[1]-y)<.025)].join(' '))}}''')
        print(json.dumps(r))
    L.close()

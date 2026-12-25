from flow import *
f=Flow(quiet=True); f.ev('()=>T_.loadStage(T_.FOES[0],{})'); f.g.wait_for_timeout(500)
print(f.ev("()=>{const o=[];for(const n of ['env','tin','lid','tray','slip','cashB','stackB','disc','dish0','dish1','dish2','dish3','btn','sew','coin']){const g=T_.St.PR[n],ix=g.index,p=g.attributes.position;const a=[9,9,9,-9,-9,-9];const s=g.drawRange.start||0,c=Math.min(ix.count,s+(g.drawRange.count===Infinity?ix.count:g.drawRange.count));for(let i=s;i<c;i++){const j=ix.getX(i);[p.getX(j),p.getY(j),p.getZ(j)].forEach((v,q)=>{a[q]=Math.min(a[q],v);a[q+3]=Math.max(a[q+3],v)})}o.push(n+' '+a.map(x=>x.toFixed(3)).join(' '))}return o.join('\\n')}"))
f.close()

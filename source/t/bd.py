from flow import *
import json
W,H=412,762
f=Flow(W,H,save=json.dumps(dict(prog=1,learned=['ade'],load=[],seen=dict(op=1)))); f.g.wait_for_timeout(300)
f.ev("()=>{document.querySelector('#title')?.remove();(async()=>{await T_.loadStage(T_.FOES[1],{});T_.G.hud.show();await T_.stage(T_.FOES[1],{});window.RES=1})()}"); f.g.wait_for_timeout(1500)
for _ in range(80):
    f.run(.1)
    if f.ev("()=>!!document.querySelector('.card')"): f.g.wait_for_timeout(650); f.g.mouse.click(206,600)
    if f.ev("()=>!!T_.G.f.palm&&!!T_.G.f.inp"): break
f.run(1.0); f.g.mouse.move(206,500); f.g.mouse.down()
for x,y in [(206,450),(120,430),(300,430),(206,380),(206,560),(100,520),(330,520)]:
    f.g.mouse.move(x,y,steps=4); f.run(.5)
    q=f.ev("()=>{const p=T_.G.f,V=T_.G.V,m=V.m,P=T_.St.proj,r=o=>[Math.round(o.x),Math.round(o.y)];const w=s=>{const a=m.c.B['wrist.'+s].getWorldPosition(p.palmP.clone()),b=m.c.B['finger3-1.'+s].getWorldPosition(p.palmP.clone());return a.lerp(b,.8)};const L=w('L'),R=w('R'),h=L.y>R.y?L:R;return {TP:r(p.palm),HPs:r(P(p.palmP)),HP:p.palmP.toArray().map(v=>+v.toFixed(3)),手:h.toArray().map(v=>+v.toFixed(3)),手s:r(P(h))}}")
    print((x,y),q); f.snap(f'{x},{y}')
f.save('bd.jpg',7,.6); f.close()

# 嘴巴近照：mo.py 輸出 → 每人四格（瞇眼、閉眼、單眨、痛）
import sys; sys.path.insert(0,'/home/claude/w/t'); out=sys.argv[1]; who=(sys.argv[2] if len(sys.argv)>2 else 'qi,yi,ade,jiu,lin,hao,bo,ma,nv,kid').split(','); sys.argv=['md','x','y']
import md; from PIL import Image
S=md.S_; F=[dict(smile=1),dict(smile=.6,teeth=.45),dict(teeth=.9,squint=.3),dict(oo=.8),dict(open=.6),dict(smile=1,open=.55,teeth=.7)]; W,H=300,220; o=Image.new('RGB',(W*6,H*len(who)),md.BG)
for r,w in enumerate(who):
    S.clear(); i=S.put(w)
    for c,f in enumerate(F):
        S.lit(k=[1.16,1.1,1.05],m=[.95,.80,.86],s=[.62,.42,.66]); S.pose(i,act='ready',lean=[0,0,0],head=[-.05,.22,0],look=[0,0],face='calm',f2=f,**md.dn); ey=S.ev("()=>window.actors[0].at('mouth',[0,0,0])[1]"); ex=S.ev("()=>window.actors[0].at('mouth',[0,0,0])[0]")
        im=S.grab('ey',W*2,H*2,[ex,ey-.01,.95],[ex,ey-.01,-.3],6.2).resize((W,H),Image.LANCZOS); o.paste(im,(c*W,r*H),im)
o.save(out); S.g.close()
